# Final Project — Autonomous Car Perception (YOLOv8)

Two Roboflow-exported YOLOv8 datasets used to train the perception pipeline
for the final project's autonomous car system. The car's control/navigation
code itself (`pros_car`, `pros_app`, etc.) is a separate, third-party
repository and is not part of this repo — see the root README's Notes
section.

## `find_pika/` — object detection

- 250 images, 2 classes (`Box`, `PikaPika`), YOLOv8 format, with
  `train/valid/test` splits.
- `train.py` — loads `yolov8m.pt`, trains for 50 epochs at 640px.
- `test.py` — a label-format sanity checker (verifies each label file has 5
  fields and normalized coordinates in `[0, 1]`).
- `README.dataset.txt` / `README.roboflow.txt` — Roboflow's own export
  notes (license: CC BY 4.0, augmentation settings).

## `segmentation/` — semantic segmentation

- 2 classes (`floor`, `wall`), same `train/valid/test` layout.
- `train.py` — loads `yolov8m-seg.pt`, trains for 100 epochs at 640px.
- Also ships Roboflow's `README.dataset.txt` / `README.roboflow.txt`.

## What's not included

Pretrained checkpoints bundled in the original Roboflow exports
(`yolo11n.pt`, `yolov8m.pt`, `yolov8m-seg.pt`) and each dataset's `runs/`
training-log folder were excluded — see the root README's Notes section.

## Demo

[錄製內容 2025-06-08 224120.mp4](<錄製內容 2025-06-08 224120.mp4>) — a recording of the system in action (~42 MB).
