import cv2
import numpy as np
from tensorflow.keras.models import load_model
import mysql.connector
import time


# Load trained model

model = load_model("model/model.h5")


# MySQL connection

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",        # change if your XAMPP MySQL has a password
        database="digit_recognizer"
    )
    cursor = connection.cursor()
    print("✅ MySQL connected successfully.")
except mysql.connector.Error as e:
    print("❌ MySQL connection error:", e)
    exit(1)


# Webcam setup

cap = cv2.VideoCapture(0)  # change index if multiple cameras
if not cap.isOpened():
    raise RuntimeError("Could not open webcam. Check camera index or permissions.")

FRAME_WIDTH = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
FRAME_HEIGHT = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
BOX_SIZE = 280  # ROI square size
x1 = FRAME_WIDTH // 2 - BOX_SIZE // 2
y1 = FRAME_HEIGHT // 2 - BOX_SIZE // 2
x2 = x1 + BOX_SIZE
y2 = y1 + BOX_SIZE


# Preprocessing function

def preprocess_roi(roi):
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    small = cv2.resize(gray, (28, 28), interpolation=cv2.INTER_AREA)
    blur = cv2.GaussianBlur(small, (3, 3), 0)
    _, th = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # Invert if background is white
    if np.mean(th) > 127:
        th = 255 - th

    th = th.astype("float32") / 255.0
    img = np.expand_dims(th, axis=-1)      # (28,28,1)
    img = np.expand_dims(img, axis=0)      # (1,28,28,1)
    return img

print("🎥 Press 'q' to quit. Put your handwritten digit inside the green box.")


# Main loop

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # mirror image

    # Draw ROI
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
    roi = frame[y1:y2, x1:x2]

    # Preprocess and predict
    x = preprocess_roi(roi)
    preds = model.predict(x, verbose=0)
    prob = float(np.max(preds))
    digit = int(np.argmax(preds))

    # Display prediction on frame
    cv2.putText(frame, f"Pred: {digit} ({prob*100:.1f}%)",
                (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 2)

    # Show processed ROI on corner
    processed_vis = (x[0, :, :, 0] * 255).astype("uint8")
    processed_vis = cv2.resize(processed_vis, (BOX_SIZE//2, BOX_SIZE//2), interpolation=cv2.INTER_NEAREST)
    ph, pw = processed_vis.shape
    frame[10:10+ph, FRAME_WIDTH-10-pw:FRAME_WIDTH-10] = cv2.cvtColor(processed_vis, cv2.COLOR_GRAY2BGR)

    cv2.imshow("Live Digit Recognition", frame)

    # Insert into MySQL
    try:
        cursor.execute(
            "INSERT INTO live_prediction (predicted_digit, probability, timestamp) VALUES (%s, %s, NOW())",
            (digit, prob)
        )
        connection.commit()
        print(f"✅ Saved to DB: Digit={digit}, Prob={prob:.2f}")
        time.sleep(0.5)  # avoid too many rapid inserts
    except mysql.connector.Error as e:
        print("❌ Error inserting into MySQL:", e)

    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# Cleanup
 
cap.release()
cv2.destroyAllWindows()
connection.close()
print("🔚 Program ended and MySQL connection closed.")
