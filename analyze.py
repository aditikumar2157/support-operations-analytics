"""Generate a synthetic support desk and summarize ticket performance."""
import argparse
import random
from pathlib import Path

import pandas as pd

AS_OF = pd.Timestamp("2025-04-01")
SEED = 42


def generate():
    rng = random.Random(SEED)
    agents = pd.DataFrame({
        "agent_id": range(1, 13),
        "team": ["Platform"] * 6 + ["Customer Support"] * 6,
    })
    tickets = []
    entries = []
    for ticket_id in range(1, 361):
        opened = AS_OF - pd.Timedelta(days=rng.randint(1, 89))
        agent_id = rng.randint(1, 12)
        priority = rng.choice(["Low", "Normal", "Normal", "High"])
        hours = rng.randint(4, 120) + (24 if agent_id <= 6 else 0)
        resolved = opened + pd.Timedelta(hours=hours)
        if resolved > AS_OF or rng.random() < 0.13:
            resolved = pd.NaT
        is_resolved = pd.notna(resolved)
        reopened = is_resolved and rng.random() < 0.14
        score = None
        if is_resolved and rng.random() < 0.78:
            score = max(1, min(5, 5 - hours // 36 + rng.choice([-1, 0, 1])))
        project = rng.choice(["Account", "Billing", "Product"])
        tickets.append((ticket_id, agent_id, project, priority, opened, resolved, reopened, score))
        for _ in range(rng.randint(0, 4)):
            entries.append((len(entries) + 1, ticket_id, rng.randint(10, 85)))
    return (
        agents,
        pd.DataFrame(tickets, columns=[
            "ticket_id", "agent_id", "project", "priority", "opened", "resolved", "reopened", "csat"
        ]),
        pd.DataFrame(entries, columns=["entry_id", "ticket_id", "minutes"]),
    )


def analyze(agents, tickets, entries):
    if (not tickets.ticket_id.is_unique or not agents.agent_id.is_unique
            or not entries.entry_id.is_unique):
        raise ValueError("Each input table must have a unique primary key")
    if not entries.ticket_id.isin(tickets.ticket_id).all() or (entries.minutes <= 0).any():
        raise ValueError("Time entries require valid tickets and positive effort")
    effort = entries.groupby("ticket_id", as_index=False).minutes.sum()
    detail = tickets.merge(agents, on="agent_id", how="left", validate="many_to_one")
    detail = detail.merge(effort, on="ticket_id", how="left", validate="one_to_one")
    detail["minutes"] = detail.minutes.fillna(0).astype(int)
    if detail.team.isna().any() or len(detail) != len(tickets) or detail.minutes.sum() != entries.minutes.sum():
        raise ValueError("Ticket or effort totals failed to reconcile")

    closed = detail.resolved.notna()
    reopened = detail.reopened
    if (detail.opened > AS_OF).any() or (detail.resolved > AS_OF).any():
        raise ValueError("Ticket timestamps exceed the snapshot date")
    if (detail.resolved < detail.opened).any() or ((reopened | detail.csat.notna()) & ~closed).any():
        raise ValueError("Inconsistent resolution, reopen or survey status")

    detail["closed"] = closed
    detail["resolution_hours"] = (detail.resolved - detail.opened).dt.total_seconds() / 3600
    detail["open_age_days"] = (AS_OF - detail.opened).dt.days.where(~closed)
    summaries = {}
    for name, group_cols in {
        "by_team": ["team"],
        "by_project_priority": ["project", "priority"],
        "by_agent": ["team", "agent_id"],
    }.items():
        summary = detail.groupby(group_cols).agg(
            tickets=("ticket_id", "size"),
            resolved=("closed", "sum"),
            reopened=("reopened", "sum"),
            median_resolution_hours=("resolution_hours", "median"),
            median_open_age_days=("open_age_days", "median"),
            effort_hours=("minutes", "sum"),
            csat_responses=("csat", "count"),
            mean_csat=("csat", "mean"),
        )
        summary["open"] = summary.tickets - summary.resolved
        summary["reopen_pct"] = 100 * summary.reopened / summary.resolved.where(summary.resolved > 0)
        summary["effort_hours"] /= 60
        if summary.tickets.sum() != len(detail) or summary.resolved.sum() != closed.sum():
            raise ValueError(f"{name} totals failed to reconcile")
        summaries[name] = summary.reset_index()

    survey = detail.loc[closed, ["resolution_hours", "csat"]].dropna()
    summaries["csat_relationship"] = pd.DataFrame([{
        "paired_responses": len(survey),
        "pearson_r": survey.resolution_hours.corr(survey.csat),
    }])
    summaries["highest_effort"] = detail.sort_values(
        ["minutes", "ticket_id"], ascending=[False, True]
    ).head(10)[["ticket_id", "team", "project", "priority", "closed", "minutes"]]
    return summaries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("results"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name, frame in analyze(*generate()).items():
        frame.to_csv(args.output / f"{name}.csv", index=False, float_format="%.4f")
    print(f"Validated and wrote five summaries to {args.output}")


if __name__ == "__main__":
    main()
