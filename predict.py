import cv2, numpy as np, tensorflow as tf
from .config import IMG_SIZE, CLASS_NAMES

# Load model
model = tf.keras.models.load_model("traffic_sign_model.h5")

# Mapping sang tiếng Việt
CLASS_NAMES_VI = {
    "Speed limit 20": "Giới hạn tốc độ 20 km/h",
    "Speed limit 30": "Giới hạn tốc độ 30 km/h",
    "Speed limit 50": "Giới hạn tốc độ 50 km/h",
    "Speed limit 60": "Giới hạn tốc độ 60 km/h",
    "Speed limit 70": "Giới hạn tốc độ 70 km/h",
    "Speed limit 80": "Giới hạn tốc độ 80 km/h",
    "End of speed limit 80": "Hết giới hạn tốc độ 80 km/h",
    "Speed limit 100": "Giới hạn tốc độ 100 km/h",
    "Speed limit 120": "Giới hạn tốc độ 120 km/h",
    "No passing": "Cấm vượt",
    "No passing >3.5t": "Cấm vượt xe >3.5 tấn",
    "Right of way": "Đường ưu tiên",
    "Priority road": "Đường ưu tiên chính",
    "Yield": "Nhường đường",
    "Stop": "Dừng lại",
    "No vehicles": "Cấm tất cả phương tiện",
    "No vehicles >3.5t": "Cấm xe >3.5 tấn",
    "No entry": "Cấm vào",
    "Danger": "Nguy hiểm",
    "Curve left": "Đường cong sang trái",
    "Curve right": "Đường cong sang phải",
    "Bumpy road": "Đường gồ ghề",
    "Slippery road": "Đường trơn trượt",
    "Road narrows right": "Đường hẹp bên phải",
    "Road work": "Công trường đang thi công",
    "Traffic lights": "Đèn giao thông",
    "Pedestrian crossing": "Vạch qua đường cho người đi bộ",
    "Children crossing": "Khu vực trẻ em qua đường",
    "Bicycle crossing": "Đường cho xe đạp",
    "Snow/ice": "Đường có tuyết/băng",
    "Animals crossing": "Khu vực động vật qua đường",
    "End of all restrictions": "Hết mọi hạn chế",
    "Turn right ahead": "Rẽ phải phía trước",
    "Turn left ahead": "Rẽ trái phía trước",
    "Ahead only": "Chỉ đi thẳng",
    "Ahead or right": "Đi thẳng hoặc rẽ phải",
    "Ahead or left": "Đi thẳng hoặc rẽ trái",
    "Keep right": "Đi bên phải",
    "Keep left": "Đi bên trái",
    "Roundabout": "Vòng xuyến",
    "End no passing": "Hết cấm vượt",
    "End no passing >3.5t": "Hết cấm vượt xe >3.5 tấn"
}

def predict_image(img_path):
    img = cv2.imread(img_path)
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img.astype("float32") / 255.0
    img = np.expand_dims(img, axis=0)
    pred = model.predict(img)
    class_id = np.argmax(pred)
    class_name_en = CLASS_NAMES[class_id]
    # Trả kết quả tiếng Việt
    return CLASS_NAMES_VI.get(class_name_en, class_name_en)
