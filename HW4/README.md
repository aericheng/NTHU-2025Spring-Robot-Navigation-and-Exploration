# HW4 — YOLOv8 Object Detection & Semantic Segmentation

Trains YOLOv8 models (via the Ultralytics API) for two tasks on an
8-class indoor dataset (Box, Carpet, Chair, Draw, Floor, Pika, Sofa, TV):
object detection and semantic segmentation.

## Key files

- `TAICA.v1i.yolov8/train.py` — loads `yolov8m.pt` and trains an object
  detector for 100 epochs at 640px.
- `TAICA_SEGMENTATION.v6i.yolov8/train.py` — loads `yolov8m-seg.pt` and
  trains a segmentation model with the same settings.
- `object_detection_best.pt` — the trained detection checkpoint (~50 MB).
  The segmentation checkpoint (`semantic_segmentation_best.pt`, ~52 MB) was
  excluded from this repo for exceeding the size limit (see root README).
- `object_detection_result.mp4`, `semantic_segmentation_result.mp4` —
  result videos of each trained model.
- `HW4_report.pdf` / `.docx` — written report.

## What's not included

Both `train.py` scripts expect a `data.yaml` plus the corresponding
image/label folders (a Roboflow export); those dataset files are not part
of this folder. Only the training scripts, the resulting detection
checkpoint, and the result videos are included.

## Report summary

`HW4_report.pdf` documents the dataset (55 images for segmentation, 135 for
detection) and compares the models tried before settling on YOLOv8m: COCO
instance segmentation, YOLOv5, YOLOv8 (n/s/m variants), and SAM2.
