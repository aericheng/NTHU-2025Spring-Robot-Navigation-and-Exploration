import os

labels_dir = r"C:\Users\airae\Downloads\Final_Project_find_pika.v1i.yolov8 (1)\test\labels"  # 根據你的資料夾路徑調整
classes = [0]  # 你的 class id 列表，例如只有 pika 就是 [0]

for filename in os.listdir(labels_dir):
    if filename.endswith(".txt"):
        with open(os.path.join(labels_dir, filename), "r") as f:
            for i, line in enumerate(f, 1):
                parts = line.strip().split()
                if len(parts) != 5:
                    print(f"{filename} line {i}: 格式錯誤")
                else:
                    class_id, *coords = parts
                    if int(class_id) not in classes:
                        print(f"{filename} line {i}: class_id 錯誤")
                    if not all(0 <= float(x) <= 1 for x in coords):
                        print(f"{filename} line {i}: 座標超出範圍")