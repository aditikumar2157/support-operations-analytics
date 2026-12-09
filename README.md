# Support ticket analysis

I analyzed support tickets, time entries, and employee data for a BI exercise. I wanted to know whether teams were keeping up with incoming tickets, which cases took the most work, and whether customers gave better scores when their tickets were resolved faster.

[Slides](https://aditikumar2157.github.io/support-operations-analytics/case-study.html) · [Notebook](ticket_trends.ipynb) · [Open in Colab](https://colab.research.google.com/github/aditikumar2157/support-operations-analytics/blob/main/ticket_trends.ipynb)

## Original exercise

- **Ticket volume.** From October through March, 200 tickets were created and 165 were resolved. October had the largest gap, with 29 created and 12 resolved.
- **Open tickets and workload.** My saved notebook shows 16 open tickets and 199 hours across the five highest-effort tickets. I used those outputs to correct the figures in the original slides.
- **Reopens and satisfaction.** The overall reopen rate was 27.5%, and Critical tickets had the highest rate at 42.3%. The correlation between satisfaction and resolution time was −0.05. I'd review reopened Critical tickets before using speed alone as a measure of support quality.

## How to run the notebook

The notebook keeps the same order as my original exercise. It compares monthly counts by project and priority, checks open ticket age, joins employee information to logged hours, and compares reopen rates and satisfaction.

Run it in Colab with the included example dataset, or add `tickets.csv`, `time_entries.csv`, and `employees.csv` and set `USE_EXAMPLE = False`. The slides use the saved results from my original analysis.

For the separate example CSV summaries, run:

```sh
python -m pip install -r requirements.txt
python analyze.py --output results
```

[Example CSV results](results/). The notebook uses all tickets as the reopen-rate denominator, as in my original exercise. The CSV summaries use resolved tickets for that measure.
