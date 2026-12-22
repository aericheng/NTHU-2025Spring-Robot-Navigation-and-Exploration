import os
from ultralytics import YOLO

if __name__ == "__main__":
    # Load a model
    model = YOLO("./yolov8m.pt")  # load an official model

    # Train the model
    model.train(
        data=os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.yaml"),   # 你的資料集設定檔路徑
        epochs=50,            # 訓練輪數，可依需求調整
        imgsz=640,            # 輸入圖片大小
        batch=16              # 批次大小，可依顯卡調整
    )
    # Evaluate the model
    results = model.val()  # evaluate the model on the validation set