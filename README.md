# Scoring a hardware launch before planning it

A pre-launch mask startup in Southeast Asia planned to launch in five cities in 164 days. I tested the plan and found its biggest risk outside the schedule, in how three companies would settle a dispute. Every schedule number here recomputes with `python3 schedule/cpm.py`.

## Summary

The launch needed three companies to work as one: the founding team, a contract factory abroad and a technology partner in a joint venture. I was the partnerships lead and the quality check on the full plan. I scored it on 25 complexity dimensions (3.48 of 4) and rebuilt its critical path from the plan's own durations. The dates were tight. The bigger gap was that no document let the three companies settle a dispute. My fix was a three-party governance charter, plus a pilot city that has to hit a target before the next cities open.

## Problem

The plan read as a scheduling job: 8 work packages, 40 tasks and one launch date. The parts that could stop the launch sat with three companies, and only one of them was bound by the plan. The RACI covered the founding team only. The risk register answered partnership failure with a task. For anyone running the program, the open question was who decides when the founders, the factory and the partner disagree about IP, price or scope.

## Inputs

The launch plan's schedule, network diagram, WBS, RACI and risk register, plus my complexity scoring. Company, people and partners are anonymized. Unit costs, product specs and anything covered by the partner's confidentiality terms are left out.

## Discovery

![The rebuilt schedule: five critical tasks, and the last 30 days have no task in the plan's network](charts/schedule.svg)

1. The governance gap carried the most weight. Socio-political complexity came out highest at 3.55, just ahead of emergent at 3.50, and one of the rows behind it is one I added to the standard model. So the case rests on the mechanism: three companies, no shared decision rights. [All 25 scores](complexity/)
2. The schedule claimed more than it showed. The plan's network ends on Day 134, which leaves 30 days before launch with no task in it. I filled them with one assumed rollout block. Its 5-day float on certifications can't be reproduced. It is 9 days if certification has to finish before mass production, and 49 if it only has to finish before launch. The plan never says which, so I assumed the stricter 9. [Schedule detail](schedule/)
3. A healthy SPI can hide a draining buffer. If certifications start 6 days late, launch still holds and SPI reads 0.97 on Day 60, yet two thirds of the float on the task closest to critical is gone.
4. The plan's documents disagreed in three places: the budget, the year-one subscriber target and the number of risks. I flagged each one for the team to settle. [QA log](QA-LOG.md)

## Execution

I proposed two controls, both about who decides and when.

- A three-party charter: decision rights over IP, pricing and market scope, an escalation path with deadlines, and a quarterly board with the IP licensor, the joint venture partner and the founders' CEO. [Sketch](GOVERNANCE.md)
- A pilot gate: the first city has to reach 1,000 subscribers at 80% daily use after 60 days before the next two cities open.

The plan called for launching all five cities at once, so a regulator or partner problem in one country would hit all five at the same time. The gate turns that into a sequence where each market informs the next. [Decisions](DECISIONS.md)

## Results and next

I have no record that the founders adopted the charter or the gate, so this case shows the analysis and the recommendation, not an outcome.

What happened next: seven months later I advised one of the founders on where to enter first and turned the call into a sourced entry brief. My calls were to aim at the 2027 haze season, treat price as the main risk, sell first to employers in Malaysia and consumers in Singapore, use private-label producers, and settle the medical or non-medical permit route first. In March I had picked a pilot city in Indonesia. With better evidence on price, permits and government risk, I moved to Malaysia first. The partner contract still came first.

## How to run

Python 3, no packages needed.

```
python3 schedule/cpm.py                  # schedule, slip table, status check
python3 schedule/cpm.py --gate rollout   # certifications gate launch instead
python3 -m unittest discover -s tests    # 15 checks
python3 charts/make_charts.py            # redraw the charts
```
