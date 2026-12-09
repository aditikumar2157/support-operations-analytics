# Support operations analytics

A ticket operations case study by Aditi Kumar with a separate Python and pandas companion. The case study revisits the original exercise’s charts on ticket flow, workload, reopens, and customer satisfaction. The runnable companion uses a fully synthetic support desk.

**Original ticket exercise** · [Full chart-led presentation](https://aditikumar2157.github.io/support-operations-analytics/case-study.html) · [Source audit and reported results](source_audit.md)

## Reproducible Python companion

The demo combines agent, ticket and time-entry tables to measure workload, resolution, backlog and customer satisfaction.

| Team | Tickets | Open | Median resolution | Median open age | Reopen rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| Customer Support | 187 | 25 | 62 hours | 39 days | 15.43% |
| Platform | 173 | 26 | 81 hours | 22.5 days | 12.24% |

In the simulated snapshot, Platform had a longer median resolution time and Customer Support had an older open backlog. Reviewing the oldest open tickets and the highest-effort cases illustrates how to turn those metrics into an operational follow-up.

Resolution hours and satisfaction had a Pearson correlation of −0.72 across 243 paired responses. The generator explicitly makes satisfaction depend in part on resolution time, so this result illustrates the calculation. All rows and findings are fictional and separate from WebMD work.

## Ticket trends and workload

[Open the rebuilt notebook in Colab](https://colab.research.google.com/github/aditikumar2157/support-operations-analytics/blob/main/ticket_trends.ipynb) or [view it on GitHub](ticket_trends.ipynb).

The notebook revisits the monthly ticket flow, effort mix, and satisfaction sections of the original BI exercise. Over the three complete months in the demo, open tickets increased from 19 at the end of January to 51 at the end of March. The April snapshot is a partial month.

The original slide deck reports conflicting open-ticket totals and does not show enough source detail to reconcile them. The published outputs are independently generated synthetic examples.

## Run the analysis

With Python 3.11+ and from the repository root:

```sh
python -m pip install -r requirements.txt
python analyze.py --output results
```

The generator uses seed 42 and a fixed April 1, 2025 snapshot. The script checks key uniqueness, unmatched tickets or agents, timestamp consistency, row counts and the reconciliation of total logged minutes. It sums effort at ticket level before joining to prevent time entries from inflating ticket counts.

## Metric definitions

- **Resolution time** is elapsed hours from opening to resolution for resolved tickets.
- **Open age** is elapsed days from opening to the snapshot for tickets still open.
- **Reopen rate** is reopened resolved tickets divided by all resolved tickets in the group.
- **Effort** sums logged minutes, with zero minutes where no entries exist.
- **CSAT** means customer satisfaction score. The mean uses answered surveys and the correlation uses resolved tickets with both measures.

[Python workflow](analyze.py) · [Result tables](results/) · [Full presentation](https://aditikumar2157.github.io/support-operations-analytics/case-study.html)
