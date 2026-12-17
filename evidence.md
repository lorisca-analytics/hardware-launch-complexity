# Evidence

How each claim in the README can be checked.

| Claim | Where to check |
|---|---|
| 25 dimensions, 3.48 of 4, category averages 3.38, 3.55, 3.50 | `complexity/scores.csv`, test `ComplexityScores` |
| Three rows added to the standard model | `added_by_me` column |
| Critical chain ends Day 134, launch Day 164 with the rollout block | `python3 schedule/cpm.py`, tests `test_launch_lands_on_day_164` and `test_team_chain_stops_at_day_134_without_the_rollout_block` |
| Certifications float 9, or 49 | `--gate rollout`, test `test_certification_float_depends_on_one_unwritten_link` |
| 6-day hold: launch holds, SPI 0.97 on Day 60, 3 days of float left | `cpm.py` status check, tests `test_six_day_hold_does_not_move_launch` and `test_spi_looks_healthy_while_buffer_drains` |
| 8 work packages, 40 tasks, five cities, 164 days | the launch plan (private) |
| Budget, subscriber and risk-count conflicts | the plan documents (private), listed in `QA-LOG.md` |
| RACI covered the founding team only, partnership failure answered with a task | the plan's RACI and risk register (private) |
| Charter topics, escalation, board seats and the pilot gate (1,000 subscribers, 80% daily use, 60 days) | my complexity review (private) |
| What happened next | my entry brief for the founder (private) |

Why each call was made is in `DECISIONS.md`.
