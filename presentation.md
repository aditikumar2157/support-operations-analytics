# Support operations analytics

A Python and pandas demonstration using a fictional support desk

---

## One row per ticket keeps counts accurate

The synthetic data represents a support desk snapshot on April 1, 2025

- **360 fictional tickets.** 309 resolved tickets and 51 open tickets across two teams.
- **Aggregate effort first.** Sum time entries by ticket before adding them to the ticket table.
- **Check the join.** Validate unique keys, preserve ticket counts and reconcile total logged minutes.

Source  ·  analyze.py  ·  results/by_team.csv  ·  synthetic demonstration data.

---

## Platform resolved tickets more slowly

Customer Support had older open tickets in the same fictional snapshot

- **81 vs. 62 hours.** Median elapsed resolution time for Platform and Customer Support, respectively.
- **22.5 vs. 39 days.** Median age of open tickets for Platform and Customer Support, respectively.
- **Review the backlog.** Use open age and logged effort to identify cases for a closer review.

Source  ·  results/by_team.csv and results/highest_effort.csv  ·  synthetic demonstration data.

---

## Satisfaction illustrates a seeded relationship

The generator links resolution time and survey scores by design

- **−0.72 correlation.** Pearson correlation across 243 resolved tickets with both a duration and a survey score.
- **Check survey coverage.** With operational data, compare respondents and nonrespondents before interpreting scores.

Source  ·  analyze.py  ·  results/csat_relationship.csv  ·  synthetic demonstration data.

---

## The simulated backlog grew over three complete months

| Month | Created | Resolved | Open at month-end |
| --- | ---: | ---: | ---: |
| January | 120 | 101 | 19 |
| February | 117 | 100 | 36 |
| March | 123 | 108 | 51 |

Created and resolved counts use their respective event dates. In this sample, billable time accounts for 88.0% of logged minutes and measures the mix of work. Compare satisfaction-band averages alongside response counts.

Source · results/monthly_flow.csv, results/billable_effort.csv and results/csat_by_resolution.csv · synthetic demonstration data.
