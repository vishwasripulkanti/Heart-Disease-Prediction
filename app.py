import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("heart_model.pkl")

st.title("❤️ Heart Disease Prediction System")

st.write("Enter patient details below:")

age = st.number_input("Age", min_value=1, max_value=120)

sex = st.selectbox("Sex", [0, 1])

cp = st.selectbox("Chest Pain Type (cp)", [0, 1, 2, 3])

trestbps = st.number_input("Resting Blood Pressure")

chol = st.number_input("Cholesterol")

fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1])

restecg = st.selectbox("Resting ECG", [0, 1, 2])

thalach = st.number_input("Maximum Heart Rate")

exang = st.selectbox("Exercise Induced Angina", [0, 1])

oldpeak = st.number_input("Oldpeak", step=0.1)

slope = st.selectbox("Slope", [0, 1, 2])

ca = st.selectbox("Number of Major Vessels", [0, 1, 2, 3, 4])

thal = st.selectbox("Thal", [0, 1, 2, 3])

if st.button("Predict"):

    features = np.array([[age, sex, cp, trestbps, chol,
                           fbs, restecg, thalach,
                           exang, oldpeak, slope,
                           ca, thal]])

    prediction = model.predict(features)

    if prediction[0] == 0:
        st.error("⚠️ Heart Disease Detected")
    else:
        st.success("✅ No Heart Disease Detected")

    