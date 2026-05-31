# 🩺 DermaAnalyse — AI Diagnostic Platform

> Application web de détection de mélanome basée sur le modèle deep learning VGG16.

---

## 📸 Captures d'écran

### 🔐 Page de Connexion
![Login](screenshots/login.png)

### 📊 Dashboard
![Dashboard](screenshots/dashboard.png)

### 🔬 Analyse IA
![Analyse](screenshots/analyse.png)

### 👥 Historique Patients
![Patients](screenshots/patients.png)

### ⚙️ Paramètres
![Paramètres](screenshots/settings.png)

---

## 🛠️ Technologies utilisées

| Technologie | Rôle |
|---|---|
| Python / Flask | Backend web |
| TensorFlow / VGG16 | Modèle de détection |
| MySQL / phpMyAdmin | Base de données |
| HTML / CSS / JavaScript | Interface utilisateur |

---

## ⚙️ Installation

### 1. Prérequis
- Python 3.8+
- XAMPP (MySQL + Apache)
- Le fichier `vgg16_melanoma_model.h5` (non inclus — trop lourd)

### 2. Installer les dépendances
```bash
pip install flask mysql-connector-python tensorflow pillow
```

### 3. Configurer la base de données
- Lancer XAMPP
- Ouvrir phpMyAdmin
- Créer la base `dermaanalyse`
- Exécuter :
```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    password VARCHAR(255)
);

CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    image_path VARCHAR(255),
    prediction VARCHAR(50),
    confidence FLOAT,
    date DATETIME DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO users (username, password) VALUES ('admin', 'admin123');
```

### 4. Lancer l'application
```bash
python app.py
```

### 5. Ouvrir dans le navigateur
```
http://localhost:5000
```

---

## 🎯 Fonctionnalités

- 🔐 Authentification sécurisée
- 🔬 Analyse d'images dermoscopiques par IA (VGG16)
- 📊 Dashboard avec statistiques en temps réel
- 👥 Historique complet des diagnostics patients
- ⚙️ Paramètres et configuration du système

---

## 👤 Auteure

**Nawel Lahmar** — ENSTAB 2026  
École Nationale des Sciences et Technologies Avancées de Borj Cédria
