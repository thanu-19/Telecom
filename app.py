from flask import Flask, render_template, request, redirect, url_for, session, flash
from pymongo import MongoClient
import pickle
import numpy as np
import os
from dotenv import load_dotenv  # <--- import dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")  # from .env

# ----- MongoDB Connection -----
client = MongoClient(os.getenv("MONGO_URI"))  # from .env
db = client["telecom"]
users_collection = db["users"]
predictions_collection = db["predictions"]

# ----- ML Model -----
model = pickle.load(open('model.pkl', 'rb'))


@app.route('/predict', methods=['POST'])
def predict():
    if 'user' not in session:
        flash("🔒 Login to continue!")
        return redirect(url_for('login'))

    encoders = pickle.load(open('label_encoders.pkl', 'rb'))

    input_data = {
        'gender': request.form['gender'],
        'SeniorCitizen': int(request.form['SeniorCitizen']),
        'Partner': request.form['Partner'],
        'Dependents': request.form['Dependents'],
        'tenure': float(request.form['tenure']),
        'PhoneService': request.form['PhoneService'],
        'MultipleLines': request.form['MultipleLines'],
        'InternetService': request.form['InternetService'],
        'OnlineSecurity': request.form['OnlineSecurity'],
        'OnlineBackup': request.form['OnlineBackup'],
        'DeviceProtection': request.form['DeviceProtection'],
        'TechSupport': request.form['TechSupport'],
        'StreamingTV': request.form['StreamingTV'],
        'StreamingMovies': request.form['StreamingMovies'],
        'Contract': request.form['Contract'],
        'PaperlessBilling': request.form['PaperlessBilling'],
        'PaymentMethod': request.form['PaymentMethod'],
        'MonthlyCharges': float(request.form['MonthlyCharges']),
        'TotalCharges': float(request.form['TotalCharges'])
    }

    # Encode categorical features
    for col, le in encoders.items():
        if col in input_data and isinstance(input_data[col], str):
            try:
                input_data[col] = le.transform([input_data[col]])[0]
            except:
                input_data[col] = 0

    # Make prediction
    features = np.array(list(input_data.values())).reshape(1, -1)
    prediction = model.predict(features)
    output = "Customer will NOT Churn" if prediction[0] == 0 else "Customer will CHURN"

    # ✅ Convert numpy types to native Python types
    clean_input_data = {}
    for key, value in input_data.items():
        if isinstance(value, (np.generic,)):
            clean_input_data[key] = value.item()
        else:
            clean_input_data[key] = value

    # ✅ Save prediction to MongoDB
    predictions_collection.insert_one({
        "username": session['user'],
        "input_data": clean_input_data,
        "prediction": output
    })

    return render_template('index.html', prediction_text=output, username=session['user'])

@app.route('/my_predictions')
def my_predictions():
    if 'user' not in session:
        flash("🔒 Please login first!")
        return redirect(url_for('login'))

    user_predictions = list(predictions_collection.find({"username": session['user']}))
    return render_template('mypredictions.html', username=session['user'], predictions=user_predictions)

@app.route('/')
def home():
    return render_template('home.html')

# ----- SIGNUP -----
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        password = request.form['password']
        confirm = request.form['confirm']

        if password != confirm:
            flash("❌ Passwords do not match!")
            return redirect(url_for('signup'))

        if users_collection.find_one({'email': email}):
            flash("⚠️ Email already registered!")
            return redirect(url_for('signup'))

        users_collection.insert_one({
            "name": name,
            "email": email,
            "phone": phone,
            "password": password
        })
        flash("✅ Account created successfully! Please login.")
        return redirect(url_for('login'))

    return render_template('signup.html')

# ----- LOGIN -----
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        user = users_collection.find_one({'email': email, 'password': password})

        if user:
            session['user'] = user['name']
            flash(f"✅ Welcome back, {user['name']}!")
            return redirect(url_for('predict_page'))
        else:
            flash("❌ Invalid email or password!")
            return redirect(url_for('login'))

    return render_template('login.html')

# ----- PREDICT PAGE -----
@app.route('/predict_page')
def predict_page():
    if 'user' not in session:
        flash("🔒 Please login first!")
        return redirect(url_for('login'))
    return render_template('index.html', username=session['user'])

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash("👋 Logged out successfully!")
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)

