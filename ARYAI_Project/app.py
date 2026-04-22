"""
ARYAI - AI-Based Herbal Medicine Recommendation System
Flask Backend
"""

from flask import Flask, render_template, request, jsonify, session
import pickle
import json
import os
import numpy as np
from datetime import datetime

app = Flask(__name__)
app.secret_key = "aryai_secret_2024"

# ─── Load Model & Data ──────────────────────────────────────────────────────
BASE = os.path.dirname(__file__)

with open(os.path.join(BASE, "model/model.pkl"), "rb") as f:
    MODEL = pickle.load(f)

with open(os.path.join(BASE, "model/symptoms.json")) as f:
    ALL_SYMPTOMS = json.load(f)

with open(os.path.join(BASE, "model/medicines.json")) as f:
    MEDICINES = json.load(f)

# ─── Routes ─────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html", symptoms=ALL_SYMPTOMS)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    selected_symptoms = data.get("symptoms", [])
    
    if not selected_symptoms:
        return jsonify({"error": "No symptoms selected"}), 400

    # Build feature vector
    features = [1 if s in selected_symptoms else 0 for s in ALL_SYMPTOMS]
    features_arr = np.array(features).reshape(1, -1)
    
    # Get top 3 predictions with probabilities
    proba = MODEL.predict_proba(features_arr)[0]
    classes = MODEL.classes_
    
    top_indices = np.argsort(proba)[::-1][:3]
    
    results = []
    for idx in top_indices:
        med_name = classes[idx]
        confidence = round(float(proba[idx]) * 100, 1)
        if confidence > 0:
            med_info = MEDICINES.get(med_name, {})
            results.append({
                "name": med_name,
                "confidence": confidence,
                "description": med_info.get("description", ""),
                "dosage": med_info.get("dosage", ""),
                "benefits": med_info.get("benefits", []),
                "precautions": med_info.get("precautions", ""),
                "category": med_info.get("category", ""),
            })

    # Save to session history
    if "history" not in session:
        session["history"] = []
    session["history"].append({
        "symptoms": selected_symptoms,
        "top_recommendation": results[0]["name"] if results else "None",
        "timestamp": datetime.now().strftime("%d %b %Y, %H:%M")
    })
    session.modified = True

    return jsonify({"recommendations": results, "symptom_count": len(selected_symptoms)})

@app.route("/medicines")
def medicines():
    return render_template("medicines.html", medicines=MEDICINES)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/history")
def history():
    h = session.get("history", [])
    return jsonify({"history": h[-10:]})  # last 10

@app.route("/api/symptoms")
def api_symptoms():
    return jsonify({"symptoms": ALL_SYMPTOMS})

if __name__ == "__main__":
    app.run(debug=True, port=5050)
