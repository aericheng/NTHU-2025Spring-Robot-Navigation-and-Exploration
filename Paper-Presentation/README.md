# Paper Presentation

Presentation script (`講稿.pdf` / `.docx`) for the course's assigned
paper-presentation. No code in this folder — presentation material only.

The paper's exact title/authors are not stated in the script itself, so
they are not reproduced here. Based on the script's content, the presented
paper covers:

- Autonomous exploration for SWaP (size/weight/power)-constrained aerial
  robots, e.g. quadrotor MAVs.
- Its core idea: integrate a deep-learning map predictor directly into a
  DRL (deep reinforcement learning) exploration policy, instead of using
  the predictor only to re-score already-observed frontiers as prior work
  did — aiming to beat frontier-based, information-based, and
  utility-function/TSP-based exploration baselines.
- A two-module architecture: a mapping/prediction module that builds
  high- and low-resolution occupancy maps and feeds an ego-centric
  low-res map to the predictor, and a planning module that turns the
  combined observed + predicted map into waypoints/trajectories.
- The map predictor itself: an encoder-decoder network with skip
  connections, trained on ~50k synthetic 2D floor plans, with a dynamic
  thresholding scheme to turn predicted probabilities into
  free/unknown/occupied cells.
