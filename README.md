# Robot Navigation and Exploration — NTHU, Spring 2025

清華大學「機器導航與探索」課程作業與期末專題（透過校際選課修讀）

## Course Info ｜ 課程資訊

- **Institution:** National Tsing Hua University (NTHU 國立清華大學研究所，透過校際選課修讀)
- **Semester:** Spring 2025（113學年度第2學期）
- **Course:** Robot Navigation and Exploration 機器導航與探索（graduate-level course）
- **Instructor:** 胡敏君 Min-Chun Hu
- **Field:** Robotics / Navigation

## Overview

This repository collects four homework assignments and the final project
from the NTHU Robot Navigation and Exploration graduate course: classical
path planning, kinematic/dynamic vehicle simulation with path tracking
controllers, a reinforcement-learning-based navigation agent trained across
multiple simulated environments, and a YOLOv8-based perception pipeline
(object detection and semantic segmentation) used in the final project's
autonomous car system.
本作業集涵蓋路徑規劃、載具運動模擬與路徑追蹤、強化學習導航代理人，以及期末專題的
YOLOv8 物件偵測與語意分割感知模組。

## Contents ｜ 內容

| Folder | Topic | Summary |
|--------|-------|---------|
| [HW1](HW1/) | Path Planning（路徑規劃） | Entry-point/demo script for grid-map path planning (A*/RRT/RRT*, selectable via CLI); the planner implementations themselves are part of the course-provided framework and are not included in this repo. |
| [HW2](HW2/) | Navigation（導航） | Navigation algorithm built on the course's kinematic/path-planning simulation framework; includes the written report. |
| [HW3](HW3/) | RL Navigation Agent & Vehicle Simulation（強化學習導航代理人與載具模擬） | A trained PPO agent (`agent.py`, `model.py`, `env_runner.py`) that outputs path-tracking actions directly (no classical PID/pursuit controller) for randomly generated cubic-spline paths, evaluated across custom kinematic models and simulators for basic, bicycle, and differential-drive vehicles; `HW3.pdf` is the course-provided assignment brief (PPO spec and grading rubric), not a self-authored report. |
| [HW4](HW4/) | YOLOv8 Object Detection & Semantic Segmentation（物件偵測與語意分割） | Training scripts, a trained object-detection checkpoint, and result videos for YOLOv8-based object detection and semantic segmentation; includes the written report (docx + pdf). |
| [Final-Project](Final-Project/) | Autonomous Car — Perception Datasets（自駕車專題感知資料集） | Roboflow-annotated object-detection (`find_pika/`) and segmentation (`segmentation/`) datasets used to train the final project's perception pipeline, plus a demo recording of the system in action. |
| [Paper-Presentation](Paper-Presentation/) | Paper Presentation Script（論文報告講稿） | Presentation script for the assigned paper presentation. |

## Notes ｜ 收錄與排除說明

This repository only includes the author's own work from a shared/team course
environment. The following were deliberately excluded:

- **Assignment spec PDFs** (e.g. `RNE2025-HW1.pdf`) — course-provided prompts, not the author's own content.
- **Third-party code repositories** used in the final project's autonomous car system: `pros_app`, `pros_car`, `pros_car-answer`, `ros2_yolo_integration` (two separate external repos), `ros2_yolo_node-answer`, `interfaces_pkg-main` — these belong to course staff/other maintainers (verified via their own git remotes) or are TA-provided answer keys.
- **Course-provided teaching materials**: the Unity simulator binary release (`release_v6_windows/`), the presented paper itself (already a published work, not the author's), and TA teaching slides/PDF on Unity vehicle control.
- **Pretrained model weights** (e.g. `yolo11n.pt`, `yolov8m.pt`, `yolov8m-seg.pt`) bundled inside the Roboflow dataset exports — third-party pretrained checkpoints, not the author's own artifact. Training run logs/checkpoints under each dataset's `runs/` folder were also excluded (large, regenerable).
- **`HW4/semantic_segmentation_best.pt`** (~52.3 MB) — excluded for exceeding the 50 MB size limit for this batch of repositories; available locally if needed.
- **`HW3/code_practice/save/*.pt`** (101 training checkpoints, ~4.8 MB total) — optional intermediate training artifacts, excluded to keep the repository lean; available locally if needed.
- **Duplicate/oversized final project deliverables**: `[id].mp4` (~193 MB, duplicated in two submission folders) and `[id]_Final_Project.zip` (~512 MB) — excluded for exceeding the 50 MB size limit; the final project demo is still represented by `Final-Project/錄製內容 2025-06-08 224120.mp4` (~42 MB). `[id]_HW4.zip` was also excluded as a duplicate repackaging of the HW4 contents above.

Each `HW*/` folder's code builds on a shared course simulation/path-planning
framework (grid maps, kinematic models, etc.) provided by the instructor;
only the author's own implementation files are included here. This repo uses
fresh commits (no imported git history) since the source folders were plain
submission directories, not version-controlled repositories.
