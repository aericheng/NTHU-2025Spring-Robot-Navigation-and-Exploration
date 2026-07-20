from ultralytics import YOLO

if __name__ == "__main__":
    # Load a model
    model = YOLO("./yolov8m.pt")  # load an official model

    # Train the model
    results = model.train(data="./data.yaml", epochs=100, imgsz = 640, workers = 8, device = 0)  # train the model on COCO128 for 3 epochs

    # Evaluate the model
    results = model.val()  # evaluate the model on the validation set