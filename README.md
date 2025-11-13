# 📞 Telecom Customer Churn Predictor

A **Machine Learning–powered Flask web application** that predicts customer churn in a telecom company using a **Random Forest Classifier**.  
This project combines **data preprocessing, model training, and an interactive web interface** to help businesses identify customers who are likely to leave — and take proactive steps to retain them. 💡

---

## 🚀 Key Features

| Feature | Description |
|----------|--------------|
| 📊 **Random Forest Model** | Predicts churn using the official [Telco Customer Churn Dataset](data/WA_Fn-UseC_-Telco-Customer-Churn.csv) |
| 🧠 **Automated Preprocessing** | Cleans and encodes categorical columns automatically |
| 💾 **Model Persistence** | Saves `model.pkl` and `label_encoders.pkl` for easy reuse |
| 🌐 **Flask Web Interface** | User-friendly form for churn prediction |
| 🧍 **User Authentication** | Signup/login for secure access |
| 🗃️ **MongoDB Integration** | Stores users and their prediction history |
| 🎨 **Responsive UI** | Clean, modern, and mobile-friendly web design |
| 🔐 **Secure Configuration** | `.env` file for secrets like MongoDB URI & Flask key |
| 🧩 **Reusable Codebase** | Easily extendable for new datasets or ML models |

---

## 🧠 How It Works

1. **Data Preprocessing & Training (`train_model.py`)**
   - Loads the Telco Churn dataset.
   - Drops `customerID` (not useful for predictions).
   - Converts `TotalCharges` to numeric, fills missing values.
   - Encodes categorical variables with `LabelEncoder`.
   - Trains a `RandomForestClassifier` and saves:
     - `model.pkl` — trained model  
     - `label_encoders.pkl` — label encoders

2. **Prediction Web App (`app.py`)**
   - Loads model & encoders at startup.
   - Provides web-based input form for user predictions.
   - Encodes user input and predicts churn probability.
   - Authenticated users can save and view past results.

---

## 🗂️ Repository Structure

```
Telecom-Customer-Churn-Predictor/
│
├── train_model.py # ML pipeline and model training
├── app.py # Flask app entry point (web server)
│
├── data/
│ └── WA_Fn-UseC_-Telco-Customer-Churn.csv # Original dataset
│
├── templates/ # Flask HTML templates
│ ├── index.html # Prediction form
│ ├── home.html # Dashboard page
│ ├── login.html # User login page
│ ├── signup.html # User signup page
│ └── mypredictions.html # Saved predictions page
│
├── static/ # CSS assets for templates
│ ├── index.css
│ ├── home.css
│ ├── auth.css
│ └── mypredictions.css
│
├── model.pkl # Trained Random Forest model
├── label_encoders.pkl # Saved label encoders (for consistent encoding)
│
├── .env # Environment variables (SECRET_KEY, MONGO_URI)
├── .gitignore # Ignore pycache, model.pkl, .env, etc.
└── README.md # Project documentation (this file)
```

## 🌐 Web Pages Overview

| Route | Description |
|--------|-------------|
| `/` | Main churn prediction form |
| `/predict` | POST endpoint that returns churn prediction |
| `/signup` | Create a new user account |
| `/login` | Log in to access the app |
| `/my_predictions` | View previously saved prediction results |
| `/logout` | Log out of the app securely |


## 💻 Running the Flask Web App

After training is complete, launch the Flask app:

```bash
python app.py

Then open your browser and visit:
🔗 http://localhost:5000

