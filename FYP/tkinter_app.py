import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw, ImageTk
import numpy as np
from tensorflow.keras.models import load_model
import mysql.connector
from datetime import datetime
 
class DigitRecognizerApp:
    def __init__(self, master):
        self.master = master
        master.title("Handwritten Digit Recognizer")

        # Load model
        self.model = load_model('model\\model.h5')

        # Connect to MySQL (XAMPP)
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="digit_recognizer"
        )
        self.cursor = self.db.cursor()

        # Canvas setup
        self.canvas = tk.Canvas(master, width=280, height=280, bg="black", cursor="cross")
        self.canvas.pack(side="left", fill="both", expand=True)
        self.canvas.bind("<Button-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw)

        # Control panel
        self.control_frame = tk.Frame(master)
        self.control_frame.pack(side="right", fill="y")

        self.label_result = tk.Label(self.control_frame, text="Draw a digit or upload an image", font=("Helvetica", 16))
        self.label_result.pack(pady=10)

        self.btn_recognize = tk.Button(self.control_frame, text="Recognize", command=self.recognize_digit)
        self.btn_recognize.pack(pady=5)

        self.btn_clear = tk.Button(self.control_frame, text="Clear", command=self.clear_canvas)
        self.btn_clear.pack(pady=5)

        self.btn_upload = tk.Button(self.control_frame, text="Upload Image", command=self.upload_image)
        self.btn_upload.pack(pady=5)

        self.image = Image.new("L", (280, 280), 0)
        self.draw_tool = ImageDraw.Draw(self.image)
        self.last_x, self.last_y = None, None

    def start_draw(self, event):
        self.last_x, self.last_y = event.x, event.y

    def draw(self, event):
        if self.last_x and self.last_y:
            self.canvas.create_line(self.last_x, self.last_y, event.x, event.y,
                                     width=15, fill="white", capstyle=tk.ROUND, smooth=tk.TRUE)
            self.draw_tool.line([self.last_x, self.last_y, event.x, event.y],
                                 fill="white", width=15)
        self.last_x, self.last_y = event.x, event.y

    def clear_canvas(self):
        self.canvas.delete("all")
        self.image = Image.new("L", (280, 280), 0)
        self.draw_tool = ImageDraw.Draw(self.image)
        self.label_result.config(text="Draw a digit or upload an image")

    def preprocess_image(self, img_pil):
        img_resized = img_pil.resize((28, 28)).convert('L')
        img_array = np.array(img_resized)
        img_array = img_array.reshape(1, 28, 28, 1)
        img_array = img_array / 255.0
        return img_array

    def recognize_digit(self):
        processed_image = self.preprocess_image(self.image)
        predictions = self.model.predict(processed_image)[0]
        predicted_digit = np.argmax(predictions)
        confidence = predictions[predicted_digit] * 100
        self.label_result.config(text=f"Predicted: {predicted_digit}\nConfidence: {confidence:.2f}%")

        # Save to MySQL
        try:
            self.cursor.execute(
                "INSERT INTO tkinter_predictions (predicted_digit, confidence, method) VALUES (%s, %s, %s)",
                (int(predicted_digit), float(confidence), "draw")
            )
            self.db.commit()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    def upload_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.gif")])
        if file_path:
            uploaded_image = Image.open(file_path).convert('L')
            self.clear_canvas()
            uploaded_image_display = uploaded_image.resize((280, 280))
            self.tk_image = ImageTk.PhotoImage(uploaded_image_display)
            self.canvas.create_image(0, 0, anchor="nw", image=self.tk_image)

            processed_image = self.preprocess_image(uploaded_image)
            predictions = self.model.predict(processed_image)[0]
            predicted_digit = np.argmax(predictions)
            confidence = predictions[predicted_digit] * 100

            self.label_result.config(text=f"Predicted: {predicted_digit}\nConfidence: {confidence:.2f}%")

            # Save to MySQL
            try:
                self.cursor.execute(
                    "INSERT INTO tkinter_predictions (predicted_digit, confidence, method) VALUES (%s, %s, %s)",
                    (int(predicted_digit), float(confidence), "upload")
                )
                self.db.commit()
            except Exception as e:
                messagebox.showerror("Database Error", str(e))

            self.image = uploaded_image_display.convert('L')
            self.draw_tool = ImageDraw.Draw(self.image)


if __name__ == "__main__":
    root = tk.Tk()
    app = DigitRecognizerApp(root)
    root.mainloop()
