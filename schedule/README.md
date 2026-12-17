# Schedule rebuild

`network.csv` holds the launch plan's activities, durations and links. `cpm.py` runs a forward and backward pass and prints start, finish and float for each task. Days count the way the plan counts them: a 25-day task that starts on Day 1 finishes on Day 25.

## The network

| Task | Days | Start | Finish | Float |
|---|---|---|---|---|
| Filtration design | 25 | 1 | 25 | 0 |
| Prototype build | 30 | 20 | 49 | 0 |
| Factory setup | 45 | 50 | 94 | 0 |
| Mass production | 40 | 95 | 134 | 0 |
| Launch rollout (assumed) | 30 | 135 | 164 | 0 |
| Certifications in five markets | 60 | 26 | 85 | 9 |
| Lab testing | 30 | 50 | 79 | 15 |
| Project charter | 12 | 1 | 12 | 72 |
| Platform partnerships | 50 | 13 | 62 | 72 |

## Two assumptions, stated

1. **Launch rollout, Day 135 to 164.** The plan's network ends with mass production on Day 134 and puts launch on Day 164 with nothing in between. I filled the gap with one 30-day block so the dates match the plan's launch day. Without it, the critical path is 134 days.
2. **Certifications gate mass production.** The plan never says what certification has to finish before. If it gates mass production, its float is 9 days. If it only gates launch, the float is 49 and it stops being a schedule risk. `--gate rollout` shows the second case.

## Where the plan's own figures don't reproduce

| Plan figure | Check |
|---|---|
| Critical chain sums to 182 days | The sum adds the charter and lab testing, which both run beside the chain, and ignores the 6 days the prototype overlaps design. Take those out and it is 134 |
| Certifications float 5 | 9, or 49 (see above) |
| Partnerships float 15 | 72 if partnerships only has to finish before rollout. The network draws no earlier link |
| Certifications finish Day 86, latest start Day 31, latest finish Day 91 | A 60-day task from Day 26 finishes Day 85. From a latest start of Day 31 it finishes Day 90 |

## Delay and status

A hold on certifications only moves launch once it is longer than the float:

| Hold (days) | 0 | 3 | 6 | 9 | 10 | 12 | 15 |
|---|---|---|---|---|---|---|---|
| Launch day | 164 | 164 | 164 | 164 | 165 | 167 | 170 |

SPI here is work-days done divided by work-days planned, read on a status day. With certifications starting 6 days late, SPI on Day 60 is 0.97 and launch still holds. Meanwhile 3 of 9 days of float are left on the task closest to critical. I would read both at every status review.
