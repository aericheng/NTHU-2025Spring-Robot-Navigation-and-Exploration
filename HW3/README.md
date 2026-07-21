# HW3 — Deep Reinforcement Learning for Path Tracking (PPO)

Trains a PPO (Proximal Policy Optimization) agent to track randomly
generated cubic-spline paths. The trained policy outputs the tracking
action directly (angular velocity / steering) — there is no classical
PID or pure-pursuit controller in the loop for this assignment; the
`PathTracking/controller.py` abstract stub present in the code is not
actually used by the training/env pipeline.

## Key files (`code_practice/`)

- `agent.py` — `PPO` class: clipped-surrogate policy loss + value loss,
  minibatch training loop.
- `model.py` — `PolicyNet` (diagonal Gaussian policy) and `ValueNet`.
- `env_runner.py` — rollout collection and GAE (generalized advantage
  estimation) computation.
- `wrapper.py` — `PathTrackingEnv`: reward shaping (distance/yaw/progress),
  cubic-spline path generation, and the observation (past/future path
  points, past yaws).
- `multi_env.py` — vectorized/parallel environments for rollout collection.
- `cubic_spline.py`, `train.py`, `play.py`, `eval.py`, `plot.py`.
- `Simulation/` — kinematic models and simulators for basic,
  bicycle, and differential-drive vehicles.

## Usage

```bash
python train.py   # train (checkpoints to ./save/model.pt)
python play.py     # visualize a rollout
python eval.py     # evaluate average return
python plot.py     # plot the learning curve
```
Requires Python 3.6+, NumPy 1.20+ (not 2.0+), OpenCV, PyTorch, Matplotlib,
Cloudpickle (per `HW3.pdf`).

## About `HW3.pdf`

This is the course-provided assignment brief/slide deck (Min-Chun Hu, NTHU)
explaining the PPO algorithm, the four TODO items, and the grading rubric —
it is **not** a self-authored report. Training checkpoints
(`save/*.pt`, 101 files) were excluded from this repo to keep it lean (see
root README).
