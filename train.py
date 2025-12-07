from .dataset import load_data
from .model import build_model

def train_and_save():
    X_train, X_val, y_train, y_val = load_data()
    model = build_model()
    history = model.fit(X_train, y_train,
                        validation_data=(X_val, y_val),
                        epochs=15, batch_size=64)
    model.save("traffic_sign_model.h5")
    print("Đã lưu model vào traffic_sign_model.h5")
if __name__ == "__main__":
    train_and_save()
