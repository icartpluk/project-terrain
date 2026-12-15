# Model contract

Project TERRAIN is an inert deterministic grid model for education and reproducibility. The canonical Python planner uses four-connected uniform-cost search with unit edge costs and no heuristic. Cells and ticks are abstract, not physical units.

The hosted dashboard replays precomputed Python results. The separate detailed replay can recompute edited maps in the browser; parity tests compare modeled results. Neither is a physical system.

## Expected behavior

| Scenario | Expected outcome when a route exists |
| --- | --- |
| Normal | GOAL_REACHED after all planned moves |
| Link loss | SAFE_STOP at the scripted fault tick before that move, if reached |
| Emergency stop | SAFE_STOP at the scripted fault tick before that move, if reached |
| Unauthorized command | SAFE_STOP at the scripted fault tick before that move, if reached |

At default fault tick 8, an injected fault records seven moves and a stop event at tick 8. If arrival precedes the fault, the model reports GOAL_REACHED. If no route exists, it reports NO_ROUTE, zero moves and safe_stop=false. This flag distinguishes modeled events, not physical safety.

The fault labels do not represent actual network failure, credential checks, braking or hardware safety mechanisms. Independent safety controls remain conceptual requirements. No physical deployment or certification follows from these results.

Run `python simulation/sim.py --output results/baseline` to obtain JSON and CSV for the default map. Record the revision and compare actual outputs against these expectations; do not treat this document as a fresh test report.
