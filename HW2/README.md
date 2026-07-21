# HW2 — Navigation (Path Tracking)

Interactive known-map navigation demo: click a point on the map, a planner
generates waypoints, the script fits a cubic-spline path through them, and a
path-tracking controller drives the simulated vehicle toward the goal.

## Key file

- `code_practice/navigation.py` — the navigation loop, mouse-click waypoint
  handling, per-simulator command generation (basic / differential-drive /
  bicycle), and the collision-handling/re-planning logic (back up, turn,
  re-plan) are the author's own implementation. The underlying planner,
  controller, and simulator *classes* it imports (`PathPlanning.*`,
  `PathTracking.controller_*`, `Simulation.simulator_*`) belong to the
  shared course framework and are not part of this repo.

## Usage (for reference, requires the course framework)

```bash
python navigation.py -s diff_drive -c pure_pursuit -p a_star -m Maps/map1.png
```
`-s` selects the simulator (`basic`/`diff_drive`/`bicycle`), `-c` the
controller (`pid`/`pure_pursuit`/`stanley`/`lqr`, availability depends on
`-s`), `-p` the planner (`a_star`/`rrt`/`rrt_star`).

## Report

`HW2_report.pdf` documents extra tuning done beyond the base assignment:
fixing a PID heading-error bug (the `arctan2` term needed to be taken
relative to the vehicle's own yaw, otherwise the car could drive 180° away
from the path), clamping angular velocity for the differential-drive PID
controller, and a "spring-like" braking behavior for the bicycle model so it
comes to a stop at the goal instead of colliding with the wall.
