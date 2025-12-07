import os
import cv2
import numpy as np
from sklearn.model_selection import train_test_split
from keras.utils import to_categorical
from .config import TRAIN_DIR, IMG_SIZE, NUM_CLASSES

def load_data():
    data = []
    labels = []

    # duyệt qua các thư mục con (00000 -> NUM_CLASSES-1)
    for class_id in range(NUM_CLASSES):
        folder = os.path.join(TRAIN_DIR, f"{class_id:05d}")  # thêm padding 5 chữ số
        if not os.path.exists(folder):
            print(f"[WARN] Không tìm thấy thư mục: {folder}")
            continue

        for file in os.listdir(folder):
            # chỉ đọc file ảnh hợp lệ
            if not file.lower().endswith((".ppm", ".jpg", ".png")):
                continue

            img_path = os.path.join(folder, file)
            img = cv2.imread(img_path)
            if img is None:
                print(f"[WARN] Không đọc được ảnh: {img_path}")
                continue

            try:
                img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
                data.append(img)
                labels.append(class_id)
            except Exception as e:
                print(f"[ERROR] Lỗi resize {img_path}: {e}")
                continue

    # chuyển sang numpy
    X = np.array(data, dtype="float32") / 255.0
    y = np.array(labels)

    if len(X) == 0:
        raise ValueError("Không load được ảnh nào. Kiểm tra lại đường dẫn hoặc định dạng file.")

    # chia train/val
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # one-hot cho nhãn
    y_train = to_categorical(y_train, num_classes=NUM_CLASSES)
    y_val = to_categorical(y_val, num_classes=NUM_CLASSES)

    print(f"[INFO] Loaded {len(X)} images.")
    print(f"[INFO] Train: {X_train.shape}, Val: {X_val.shape}")

    return X_train, X_val, y_train, y_val


# test nhanh khi chạy trực tiếp file này
if __name__ == "__main__":
    X_train, X_val, y_train, y_val = load_data()
    print("Train samples:", len(X_train))
    print("Val samples:", len(X_val))
