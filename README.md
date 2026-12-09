# Support ticket analysis

I looked at ticket volume, logged hours, reopen rates and satisfaction for a BI exercise. I went back through the original notebook and corrected two figures from my slides. Its saved output shows **16 open tickets** and **199 logged hours across the five highest-effort tickets**.

[Slides](https://aditikumar2157.github.io/support-operations-analytics/case-study.html)

## Python demo

I used a fictional support desk to show the analysis in a form anyone can run. There are 360 tickets, split across two teams. The demo counts tickets by the month they were opened or resolved, rolls time entries up to one row per ticket, and compares resolution time and satisfaction. The example survey scores partly depend on resolution time by design.

[Open in Colab](https://colab.research.google.com/github/aditikumar2157/support-operations-analytics/blob/main/ticket_trends.ipynb) · [Notebook](ticket_trends.ipynb) · [CSV results](results/)

## Run it

```sh
python -m pip install -r requirements.txt
python analyze.py --output results
```

The demo measures open ticket age as of April 1, 2025 and calculates reopen rates among resolved tickets. My original exercise used all tickets as the reopen denominator. The original CSVs aren't available here, so the case study uses saved notebook results. One high-effort ticket was marked resolved with a missing resolution date. The open-ticket ages reflect the date when the original notebook ran.
