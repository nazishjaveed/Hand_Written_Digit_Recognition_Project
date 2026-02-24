# Handwritten Digit Recognition

## 📌 Overview

This project implements a **Handwritten Digit Recognition System** using
**Deep Learning**, specifically a **Convolutional Neural Network
(CNN)**.\
It can classify digits (0--9) from images and supports both **desktop**
and **web-based** interfaces.

------------------------------------------------------------------------

## 📖 Abstract

The goal of this project is to build a system capable of recognizing
handwritten digits with high accuracy.\
A CNN model is trained on datasets such as MNIST and USPS.\
The system provides: - A user-friendly interface (Desktop/Web) -
Real-time prediction support - Database logging for analysis

Potential applications include: - Automated form processing\
- Bank cheque verification\
- Postal code recognition

------------------------------------------------------------------------

## ✅ Functional Requirements

### **1. Data Collection & Preprocessing**

-   Use MNIST or Kaggle datasets\
-   Resize, normalize, and remove noise from images

### **2. Model Development**

-   CNN model using TensorFlow/Keras\
-   Apply dropout, batch normalization\
-   Optimize accuracy through hyperparameter tuning

### **3. User Interface**

#### **Desktop App (Tkinter/PyQt):**

-   Draw or upload digits\
-   Display prediction + confidence score

#### **Web App (Flask/Django):**

-   Upload image and receive prediction

### **4. Real-Time Recognition**

-   Webcam/touch input digit capture\
-   Real-time prediction display

### **5. Database Integration**

-   Store user images, predictions, logs\
-   SQLite/MySQL supported

### **6. Evaluation & Optimization**

-   Metrics: precision, recall, F1-score\
-   Use data augmentation for better performance

------------------------------------------------------------------------

## 🛠 Tools & Technologies

### **Programming Language**

-   Python

### **Libraries**

-   TensorFlow/Keras\
-   OpenCV\
-   Pillow\
-   Flask/Django\
-   Tkinter / PyQt

### **Datasets**

-   MNIST\
-   USPS (Kaggle)\
-   Kanji Handwritten Dataset

### **Database**

-   SQLite / MySQL

### **Pretrained Models (Optional)**

-   VGG16\
-   ResNet

------------------------------------------------------------------------

## 🖥 Hardware Requirements

-   **CPU:** Intel i5 or Ryzen 5+\
-   **RAM:** Minimum 4GB\
-   **GPU:** Optional (helps training)\
-   **Storage:** Few hundred MB

------------------------------------------------------------------------

## 👩‍🏫 Supervisor

**Madiha Faqir Hussain**\
📧 madiha.hussain@vu.edu.pk\
💬 Skype: madiha.akhtar74

------------------------------------------------------------------------

## 📁 Project Structure (Recommended)

    /project
    │── data/
    │── models/
    │── static/
    │── templates/
    │── src/
    │   ├── train.py
    │   ├── preprocess.py
    │   ├── predict.py
    │── app.py (Flask app)
    /README.md

------------------------------------------------------------------------

## 🚀 How to Run

### **1. Install Dependencies**

    pip install tensorflow keras opencv-python pillow flask

### **2. Train the Model**

    python src/train.py

### **3. Run the Web App**

    python app.py

------------------------------------------------------------------------

## 🙌 Acknowledgments

-   MNIST dataset creators\
-   Kaggle dataset contributors\
-   Virtual University Faculty
