from flask import Flask, render_template, request
import pickle
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image

# Initialize Flask app
app = Flask(__name__)

# Load .pkl data and model
with open("best_model.pkl", "rb") as f:
    data = pickle.load(f)

print("Model keys:", data.keys())

model = tf.keras.models.load_model(data["model_path"])  # Load model
print("Model loaded successfully.")

# Home route – shows upload form
@app.route('/')
def home():
    return render_template('result.html')  # merged HTML file

# Prediction route – handles uploaded image
@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return "No file uploaded"

    file = request.files['file']
    if file.filename == '':
        return "No selected file"

    # Save and process the image
    img_path = "static/uploaded_image.jpg"
    file.save(img_path)

    img = image.load_img(img_path, target_size=(224, 224))  # adjust size if needed
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Predict
    pred = model.predict(img_array)[0][0]
    label = "Female" if pred > 0.5 else "Male"

    return render_template("result.html", prediction=label, img_path=img_path)

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
    
       
