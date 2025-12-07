import os

# Thư mục gốc project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Đường dẫn dataset
DATA_DIR = os.path.join(BASE_DIR, "data", "GTSRB")
TRAIN_DIR = os.path.join(DATA_DIR, "Training")
TEST_DIR = os.path.join(DATA_DIR, "Final_Test")

# Kích thước ảnh chuẩn hóa (resize)
IMG_SIZE = 48

# Số class trong GTSRB
NUM_CLASSES = 43

# Đường dẫn lưu model
MODEL_PATH = os.path.join(BASE_DIR, "traffic_sign", "traffic_sign_model.h5")

# Tên các lớp (43 class của GTSRB)
CLASS_NAMES = [
    "Speed limit 20", "Speed limit 30", "Speed limit 50",
    "Speed limit 60", "Speed limit 70", "Speed limit 80",
    "End of speed limit 80", "Speed limit 100", "Speed limit 120",
    "No passing", "No passing >3.5t", "Right of way", "Priority road",
    "Yield", "Stop", "No vehicles", "No vehicles >3.5t", "No entry",
    "Danger", "Curve left", "Curve right", "Bumpy road", "Slippery road",
    "Road narrows right", "Road work", "Traffic lights", "Pedestrian crossing",
    "Children crossing", "Bicycle crossing", "Snow/ice", "Animals crossing",
    "End of all restrictions", "Turn right ahead", "Turn left ahead",
    "Ahead only", "Ahead or right", "Ahead or left", "Keep right", "Keep left",
    "Roundabout", "End no passing", "End no passing >3.5t"
]
