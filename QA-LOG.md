# QA log

What I flagged while checking the launch plan, and how this repo treats each item. "Flagged" means I raised it and left the call with the team. I have no record of which version they settled on.

| Item | What I found | Here |
|---|---|---|
| Budget | The headline total and the allocation table gave different figures | Budget left out of the case |
| Year-one subscribers | Two documents gave different targets | Left out |
| Number of risks | The register summary said 20. The appendix listed 25 | Left out |

Found while rebuilding the schedule for this repo:

| Item | What I found | Here |
|---|---|---|
| Last 30 days | The network ends Day 134. Launch is Day 164 | Assumed rollout block, labelled |
| Certifications float | Stated as 5. Reproduces as 9, or 49 | Both cases in `schedule/` |
| Day counts | Certifications finish and latest finish were each one day late for a 60-day task | Corrected |
| Appendix row numbers | Numbered one lower than the schedule export, so seven rows named themselves as their own predecessor | A test refuses that network |
| Two diagram boxes | Legal review and marketing ops had a float but no dates or links | Left out of the network |
