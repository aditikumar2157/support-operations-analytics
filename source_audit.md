# Original ticket exercise notes

I checked my original slides against the saved notebook outputs. The original CSVs aren’t available, so these notes record which figures I used and where I found them.

## Monthly ticket flow

The original slide 4 chart reports the following counts. Net events are created minus resolved in the same calendar month.

| Month | Created | Resolved | Net events |
| --- | ---: | ---: | ---: |
| Oct 2024 | 29 | 12 | +17 |
| Nov 2024 | 35 | 27 | +8 |
| Dec 2024 | 34 | 30 | +4 |
| Jan 2025 | 38 | 30 | +8 |
| Feb 2025 | 33 | 36 | −3 |
| Mar 2025 | 31 | 30 | +1 |
| **Total** | **200** | **165** | **+35** |

To calculate the backlog from these counts, I’d also need the number of tickets already open in October and the rules for handling status changes.

## Evidence review

| Original exhibit | What it supports | Follow-up |
| --- | --- | --- |
| Slides 7–8, open age | The notebook filters to Open and prints 16, matching the histogram and superseding the caption of 6. | Quote 16 for that saved run. The code used the current run date to calculate ages. |
| Slides 11–12, workload | 88.2% of hours were reported as billable. The recovered notebook reports 42.5, 41.9, 40.3, 37.7 and 36.6 hours, totaling 199.0. This supersedes the slide’s 97-hour list. | Investigate why one of those tickets was marked Resolved with a missing resolution date. |
| Slide 14, reopen rates | The exercise reported 27.5% overall and 42.3% for Critical tickets. | The notebook denominator is all tickets in the group and the numerator is tickets with a positive reopen count. Confirm a follow-up window before operational comparisons. |
| Slide 15, satisfaction | Reported Pearson r was −0.05. The highest displayed mean was 3.94 for 20–25 days. | Retrieve response counts and case mix by band. The displayed peak does not support a service-time target. |

[Run the separate demo](README.md#run-it) using fictional ticket data.
