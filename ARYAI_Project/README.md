# 🌿 ARYAI – AI-Based Herbal Medicine Recommendation System

An intelligent web application that recommends herbal medicines based on user symptoms using Machine Learning.

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Train the AI model (only needed once)
python model/train_model.py

# 3. Run the application
python app.py

# 4. Open in browser
http://localhost:5050
```

## 📁 Project Structure

```
aryai/
├── app.py                  # Flask backend
├── requirements.txt
├── model/
│   ├── train_model.py      # ML training script
│   ├── model.pkl           # Trained Random Forest model
│   ├── symptoms.json       # All 63 symptoms
│   └── medicines.json      # Herbal medicine knowledge base
└── templates/
    ├── index.html          # Main predictor page
    ├── medicines.html      # Medicine encyclopedia
    └── about.html          # About page
```

## 🔬 Tech Stack

- **Frontend:** HTML5, Bootstrap 5, JavaScript, Font Awesome
- **Backend:** Python 3, Flask
- **AI Model:** Random Forest Classifier (scikit-learn)
- **Data:** JSON-based knowledge base (3NF normalized)

## 🌿 Features

- Select from 63 symptoms via searchable chip UI
- Get top-3 AI-powered herbal medicine recommendations
- Confidence scores for each recommendation
- Dosage, benefits, precautions for every herb
- 20+ herbs in the encyclopedia
- Session history tracking
- Fully responsive design

## ⚠️ Disclaimer

This is an educational project. Always consult a qualified healthcare practitioner before using herbal medicines.
