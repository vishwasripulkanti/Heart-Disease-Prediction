# ❤️ Heart Disease Prediction System

## 📌 Project Overview

This project predicts the likelihood of heart disease based on patient medical data using Machine Learning classification algorithms(Random Forest).

The system analyzes various health parameters such as age, blood pressure, cholesterol, chest pain type, ECG results, and maximum heart rate to determine whether a patient is likely to have heart disease.



## 🎯 Objective

To build a machine learning model that can predict heart disease from structured medical data and provide predictions through a simple Streamlit web application.



## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* Joblib
* Streamlit



## 📊 Dataset Features

The dataset contains the following attributes:

* Age
* Sex
* Chest Pain Type (cp)
* Resting Blood Pressure (trestbps)
* Cholesterol (chol)
* Fasting Blood Sugar (fbs)
* Resting ECG (restecg)
* Maximum Heart Rate (thalach)
* Exercise Induced Angina (exang)
* Oldpeak
* Slope
* Number of Major Vessels (ca)
* Thal
* Target



## 🤖 Machine Learning Algorithms Used

1. Logistic Regression
2. Support Vector Machine (SVM)
3. Random Forest Classifier



## 📈 Model Performance

| Algorithm           | Accuracy |
| ------------------- | -------- |
| Logistic Regression | 79.51%   |
| SVM                 | 68.29%   |
| Random Forest       | 98.54%   |

### Best Performing Model

Random Forest Classifier achieved the highest accuracy of 98.54% and was selected for deployment.



## 🚀 How to Run the Project

### Clone Repository

git clone <repository-url>
cd Disease_Prediction


### Create Virtual Environment


python3 -m venv venv
source venv/bin/activate


### Install Dependencies


pip install -r requirements.txt


### Run Application

streamlit run app.py




## 📂 Project Structure

Disease_Prediction/

├── dataset/

│   └── heart.csv

├── train.py

├── app.py

├── heart_model.pkl

├── requirements.txt

└── README.md


## 🌟 Future Enhancements

* Add more disease datasets
* Improve UI design
* Deploy on Streamlit Cloud
* Add graphical visualizations



## 👨‍💻 Author

Developed as part of the CodeAlpha Machine Learning Internship.

