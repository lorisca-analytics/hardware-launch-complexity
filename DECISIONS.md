# Decisions

Each entry: the options, the one I picked, and what it costs.

## 1. Lead with the governance gap, not the top-scoring category
- Options: lead with socio-political complexity as the highest category, or lead with the governance mechanism.
- Picked: the mechanism. Socio-political scored 3.55 against emergent at 3.50, and one of the rows behind it is one I added. Without that row the two tie. A 0.05 lead is too thin to carry the case, so the mechanism carries it: three companies with no shared decision rights.
- Cost: the scoring points at the gap. It doesn't prove it.

## 2. Rebuild the schedule from the plan's own durations
- Options: quote the plan's critical path, float and delay figures, or recompute them.
- Picked: recompute. Every number in `schedule/` comes from `cpm.py` and can be checked by running it.
- Cost: several of the plan's figures don't survive (see the schedule README), which makes the plan look weaker than its slides.

## 3. Fill Day 135 to 164 with one assumed block
- Options: report a 134-day critical path, or add a rollout block so the network ends on the plan's launch day.
- Picked: the block, labelled as assumed in `network.csv`, the chart and the README. The plan's launch campaign is the likely real task.
- Cost: one activity in the network is mine, not the plan's.

## 4. Certifications gate mass production
- Options: gate mass production (float 9) or gate launch only (float 49).
- Picked: mass production as the default, with the other case one flag away. It is the stricter reading and matches the plan calling certification near-critical.
- Cost: the float figure depends on an assumption. The README says so.

## 5. Replace a subscriber ratio with a schedule SPI
- Options: keep an SPI built from subscribers against a target, or compute SPI from planned and finished work.
- Picked: work-days. No subscribers exist before a Day 164 launch, and subscriber counts measure sales. Schedule progress needs a measure of work.
- Cost: the SPI is undramatic (0.97). That turned into the finding: SPI alone would have read as on track while the float drained.

## 6. Leave the budget, forecasts and unit costs out
- Options: show them with the conflicts noted, or leave them out.
- Picked: out. The budget figures conflict, the forecasts came from the wider plan, and unit costs belong to the company.
- Cost: no financial view of the launch in this repo.

## 7. Name no cities, people or partners
- Options: keep the real names for color, or anonymize.
- Picked: anonymize. The company is real and still forming, and its partner terms are confidential.
- Cost: less local detail in the story.
