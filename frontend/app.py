import streamlit as st
import requests
import pandas as pd

# Title and description with emojis and markdown
st.markdown("## 🚗 **Car MPG Prediction App**")
st.markdown("Enter the car's features below to predict its **Miles Per Gallon (MPG)**. Let's go! 🎯")

# Colorful divider
st.markdown("---")

# Input fields with emojis
st.markdown("### Car Specifications")
cylinders = st.number_input(" Cylinders", min_value=3, max_value=12, value=4)
displacement = st.number_input(" Displacement (cu in)", min_value=68.0, max_value=455.0, value=150.0)
horsepower = st.number_input("Horsepower", min_value=46.0, max_value=230.0, value=100.0)
weight = st.number_input("Weight (lbs)", min_value=1613.0, max_value=5140.0, value=2500.0)
acceleration = st.number_input("Acceleration (0–60 mph)", min_value=8.0, max_value=24.8, value=15.0)
model_year = st.number_input("Model Year", min_value=70, max_value=82, value=76)
origin = st.selectbox("Origin", options=["usa", "europe", "japan"])

# Colorful divider
st.markdown("---")

# Predict button
if st.button("Predict MPG"):
    # Prepare data for API
    data = {
        "cylinders": cylinders,
        "displacement": displacement,
        "horsepower": horsepower,
        "weight": weight,
        "acceleration": acceleration,
        "model_year": model_year,
        "origin": origin,
        "name": "car"  # placeholder to match training columns
    }

    # Send POST request to Flask API
    with st.spinner("🔄 Sending data to model..."):
        try:
            response = requests.post("http://127.0.0.1:5000/predict", json=data)
            if response.status_code == 200:
                result = response.json()
                st.markdown(f"### **Predicted MPG:** `{result['prediction']:.2f}`")
            else:
                st.markdown("### **Prediction failed. Please check your inputs or try again.**")
        except Exception as e:
            st.markdown(f"### **Connection error:** `{e}`")

# Footer
st.markdown("---")
st.markdown("Made with ❤️ using Streamlit and Flask")
st.markdown("Developed by Shaik Imran Nazeer😍")