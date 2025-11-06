# 💫 Gender Detection Web App

A deep learning web application that predicts a person’s gender from an uploaded image using a **MobileNetV2** model.  
Built with **Flask**, **TensorFlow/Keras**, and a **futuristic glowing UI**. ⚡  

---

## 🧠 Features
✅ Upload an image and get **real-time gender prediction** (Male / Female)  
✅ Shows **confidence percentage**  
✅ Displays **uploaded image with result**  
✅ Stylish **AI-themed neon UI** (dark + glowing)  
✅ Built with Flask backend and Keras model  

---

## 🏗️ Tech Stack

| Component     | Technology               |
|----------------|--------------------------|
| **Frontend**   | HTML, CSS |
| **Backend**    | Flask (Python) |
| **Model**      | TensorFlow / Keras (MobileNetV2) |
| **Language**   | Python 3.10+ |

---


## 📂 Project Structure


*Gender_Detection*


--app.py # Flask application

--best_model.keras # Trained gender detection model


--static/ # Static assets (images, CSS)

   └── uploaded_images/ # Uploaded images appear 

--templates

    └── result.html # Main HTML (frontend UI)


🧩 Model Info

Base Model: MobileNetV2 (pretrained on ImageNet)

Architecture:
GlobalAveragePooling → Dense → Dropout → Sigmoid

Loss Function: Binary Crossentropy

Optimizer: Adam

Output: Male / Female

Metric: Accuracy

🖥️ How It Works

Upload an image through the web interface.

The image is preprocessed and passed to the trained model.

The Flask backend runs the model prediction.

The result (Male/Female + confidence score) is displayed with the uploaded image.

Dataset: kagglehub.dataset_download("trainingdatapro/gender-detection-and-classification-image-dataset")

💡 Author

Developed by Rohini 💻
✨ "AI isn’t magic — it’s math, art, and logic combined." ✨


