from ultralytics import YOLO

if __name__ == "__main__":
    # Load a model
    model = YOLO("./yolov8m-seg.pt")  # load an official model

    # Train the model
    results = model.train(data=r"C:\Users\airae\Desktop\交大\機器導航與探索\Final_Project\Final_Project_segmentation.v1i.yolov8\data.yaml", epochs=100, imgsz = 640, workers = 8, device = 0)  # train the model on COCO128 for 3 epochs