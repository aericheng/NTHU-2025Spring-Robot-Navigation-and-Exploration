# HW1 — Path Planning

Grid-map path planning demo. The script lets you pick a planner (A*, RRT, or
RRT*) and optionally smooth the resulting path with a cubic spline before
drawing it on the map.

## Key file

- `code_practice/path_planning.py` — loads a binary occupancy map, dilates
  obstacles for a configuration space, runs the selected planner between a
  fixed start/goal pair, and displays the result with OpenCV.

## What's not included

This file is only the entry-point script. It imports the planner classes
(`PlannerAStar`, `PlannerRRT`, `PlannerRRTStar`) and the cubic-spline helper
from a `PathPlanning` package, and reads `Maps/map2.png` — none of which are
part of this repo (they belong to the shared course framework, see the root
README's Notes section). As a result the script cannot be run standalone
here; it documents the CLI/algorithm-selection structure the author wrote
around the framework.

## Usage (for reference, requires the course framework)

```bash
python path_planning.py --planner a_star       # or rrt / rrt_star
python path_planning.py --planner rrt --smooth # smooth the path with a cubic spline
```

No written report or assignment spec is included for this homework (the
spec PDF `RNE2025-HW1.pdf` was excluded — see root README).
