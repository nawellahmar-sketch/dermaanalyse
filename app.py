from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector
import numpy as np
from PIL import Image
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'dermaanalyse_secret'

# Load VGG16 model
import tensorflow as tf
model = tf.keras.models.load_model('vgg16_melanoma_model.h5')

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="dermaanalyse"
    )

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        session['user'] = username
        return redirect(url_for('dashboard'))
    return render_template('login.html')
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT COUNT(*) as total FROM patients")
    total = cursor.fetchone()['total']
    cursor.execute("SELECT COUNT(*) as mal FROM patients WHERE prediction='Malignant'")
    mal = cursor.fetchone()['mal']
    db.close()
    return render_template('dashboard.html', total=total, malignant=mal, benign=total-mal)

@app.route('/analyse', methods=['GET', 'POST'])
def analyse():
    if 'user' not in session:
        return redirect(url_for('login'))
    result = None
    if request.method == 'POST':
        file = request.files['image']
        if file:
            filename = datetime.now().strftime("%Y%m%d%H%M%S") + "_" + file.filename
            path = os.path.join('static/uploads', filename)
            file.save(path)
            img = Image.open(path).resize((224, 224))
            img_array = np.array(img) / 255.0
            img_array = np.expand_dims(img_array, axis=0)
            prediction = model.predict(img_array)[0][0]
            label = "Malignant" if prediction > 0.5 else "Benign"
            confidence = float(prediction) if prediction > 0.5 else float(1 - prediction)
            db = get_db()
            cursor = db.cursor()
            cursor.execute(
                "INSERT INTO patients (image_path, prediction, confidence) VALUES (%s, %s, %s)",
                (filename, label, round(confidence * 100, 2))
            )
            db.commit()
            db.close()
            result = {'label': label, 'confidence': round(confidence * 100, 2), 'image': filename}
    return render_template('analyse.html', result=result)

@app.route('/patients')
def patients():
    if 'user' not in session:
        return redirect(url_for('login'))
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM patients ORDER BY date DESC")
    data = cursor.fetchall()
    db.close()
    return render_template('patient.html', patients=data)

@app.route('/settings')
def settings():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('settings.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)