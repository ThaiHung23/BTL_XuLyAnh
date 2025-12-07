import os
import sys
import tkinter as tk
from tkinter import filedialog, ttk
from PIL import Image, ImageTk
from .predict import predict_image  # import từ file predict.py


def run_gui():
    root = tk.Tk()
    root.title("Traffic Sign Recognition 🚦")
    root.geometry("900x600")
    root.configure(bg="#e9eef6")

    # ---- Notebook (2 tab) ----
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    # ================= Tab 1: Giới thiệu nhóm =================
    page_info = tk.Frame(notebook, bg="white")
    notebook.add(page_info, text="👥 Giới thiệu nhóm")

    label_intro = tk.Label(page_info, text="👥 Thành viên nhóm",
                           font=("Helvetica", 20, "bold"), fg="#1a237e", bg="white")
    label_intro.pack(pady=20)

    # Danh sách thành viên
    members = [
        "1. Hoàng Trọng Giáp - 20223729 (Nhóm trưởng)",
        "2. Trần Thị B - 20210002",
        "3. Lê Văn C - 20210003",
    ]

    for m in members:
        tk.Label(page_info, text=m,
                 font=("Helvetica", 14), bg="white", fg="#333").pack(pady=5, anchor="w", padx=50)

    # ================= Tab 2: Nhận diện biển báo =================
    page_recognition = tk.Frame(notebook, bg="#e9eef6")
    notebook.add(page_recognition, text="🔍 Nhận diện biển báo")

    # ---- Tiêu đề ----
    title = tk.Label(page_recognition, text="🚦 Nhận diện biển báo giao thông 🚦",
                     font=("Helvetica", 20, "bold"), bg="#e9eef6", fg="#1a237e")
    title.pack(pady=15)

    # ---- Frame chính: chia trái - phải ----
    main_frame = tk.Frame(page_recognition, bg="#e9eef6")
    main_frame.pack(pady=10, padx=10, fill="both", expand=True)

    # ---- Panel hiển thị ảnh (trái) ----
    panel_frame = tk.LabelFrame(main_frame, text="Ảnh đã chọn",
                                font=("Helvetica", 12, "bold"), bg="white", fg="#333",
                                bd=2, relief="groove", padx=10, pady=10)
    panel_frame.pack(side="left", padx=20, pady=10)

    panel = tk.Label(panel_frame, bg="white")
    panel.pack(padx=10, pady=10)

    # ---- Frame kết quả (phải) ----
    result_frame = tk.LabelFrame(main_frame, text="Kết quả nhận diện",
                                 font=("Helvetica", 12, "bold"), bg="white", fg="#333",
                                 bd=2, relief="groove", padx=20, pady=20)
    result_frame.pack(side="right", padx=20, pady=10, fill="both", expand=True)

    label_result = tk.Label(result_frame, text="Chưa có kết quả",
                            font=("Helvetica", 16, "bold"), bg="white", fg="#555",
                            wraplength=350, justify="left")
    label_result.pack(pady=40, anchor="center")

    # ---- Hàm mở ảnh ----
    def open_image():
        file_path = filedialog.askopenfilename(
            title="Chọn ảnh biển báo",
            filetypes=[("Image files", "*.jpg *.png *.jpeg")]
        )
        if not file_path:
            return

        # Hiển thị ảnh
        img = Image.open(file_path)
        img = img.resize((300, 300))
        img_tk = ImageTk.PhotoImage(img)
        panel.config(image=img_tk)
        panel.image = img_tk

        # Dự đoán
        result = predict_image(file_path)
        label_result.config(text=f"👉 {result}", fg="#0d47a1")

    # ---- Nút chọn ảnh ----
    btn_open = tk.Button(page_recognition, text="📂 Chọn ảnh biển báo", command=open_image,
                         font=("Helvetica", 13, "bold"),
                         bg="#1a73e8", fg="white", activebackground="#0c47a1",
                         relief="flat", bd=0, padx=20, pady=10)
    btn_open.pack(pady=15)

    root.mainloop()


if __name__ == "__main__":
    run_gui()
