import os
from ultralytics import YOLO

if __name__ == "__main__":
    # Load a model
    model = YOLO("./yolov8m-seg.pt")  # load an official model

    # Train the model
    results = model.train(data=os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.yaml"), epochs=100, imgsz = 640, workers = 8, device = 0)  # train the model on COCO128 for 3 epochs