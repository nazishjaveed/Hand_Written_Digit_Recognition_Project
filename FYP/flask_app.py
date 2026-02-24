import os
import numpy as np
import mysql.connector
from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from PIL import Image

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load model
MODEL_PATH = 'model/best_model.keras'
model = load_model(MODEL_PATH)

# ✅ Connect Flask to XAMPP MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",         # default XAMPP username
    password="",         # default XAMPP has no password
    database="digit_recognizer"  # make sure you created this
)
cursor = db.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INT AUTO_INCREMENT PRIMARY KEY,
        filename VARCHAR(255),
        predicted_digit INT
    )
""")

# Preprocess image
def preprocess_image(image_path):
    img = Image.open(image_path).convert('L').resize((28, 28))
    img_array = np.array(img).reshape(1, 28, 28, 1) / 255.0
    return img_array

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    uploaded_image_url = None
    error = None

    if request.method == 'POST':
        try:
            file = request.files['file']
            if file and file.filename != '':
                filename = file.filename
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                uploaded_image_url = f"/{app.config['UPLOAD_FOLDER']}/{filename}"

                processed_image = preprocess_image(filepath)
                pred = model.predict(processed_image)
                predicted_label = int(np.argmax(pred))

                # ✅ Save prediction to MySQL
                cursor.execute(
                    "INSERT INTO flask_predictions (filename, predicted_digit) VALUES (%s, %s)",
                    (filename, predicted_label)
                )
                db.commit()

                return render_template('index.html',
                                       prediction=predicted_label,
                                       uploaded_image_url=uploaded_image_url)
            else:
                error = "Please upload an image first."
        except Exception as e:
            error = f"Prediction failed: {str(e)}"

    return render_template('index.html',
                           prediction=prediction,
                           uploaded_image_url=uploaded_image_url,
                           error=error)

if __name__ == '__main__':
    app.run(debug=True)
