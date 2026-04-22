"""
ARYAI - AI-Based Herbal Medicine Recommendation System
Model Training Script
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle
import json

# ─── Herbal Medicine Dataset ────────────────────────────────────────────────
# Each medicine mapped to its primary symptoms
DATA = [
    # Medicine, Symptoms (comma separated)
    ("Tulsi (Holy Basil)", "cough,cold,fever,sore throat,headache,stress,anxiety"),
    ("Ashwagandha", "stress,anxiety,fatigue,weakness,insomnia,low energy,depression"),
    ("Turmeric", "inflammation,joint pain,indigestion,skin rash,wound,arthritis,liver problem"),
    ("Ginger", "nausea,vomiting,indigestion,cold,cough,stomach pain,bloating,motion sickness"),
    ("Neem", "skin rash,acne,fungal infection,fever,diabetes,blood purifier,dandruff"),
    ("Amla (Indian Gooseberry)", "hair fall,vitamin c deficiency,constipation,acidity,weak immunity,eye problem"),
    ("Brahmi", "memory loss,anxiety,stress,insomnia,depression,headache,concentration"),
    ("Triphala", "constipation,indigestion,obesity,eye problem,skin problem,detox,bloating"),
    ("Giloy (Guduchi)", "fever,dengue,malaria,diabetes,immunity,arthritis,digestive problem"),
    ("Shatavari", "hormonal imbalance,menstrual pain,low energy,infertility,fatigue,menopause"),
    ("Mulethi (Licorice)", "cough,sore throat,acidity,stomach ulcer,skin problem,liver problem"),
    ("Arjuna", "heart problem,high blood pressure,chest pain,cholesterol,weakness"),
    ("Moringa", "malnutrition,fatigue,weakness,diabetes,high blood pressure,inflammation"),
    ("Fennel Seeds", "bloating,indigestion,acidity,bad breath,gas,stomach pain,constipation"),
    ("Cinnamon", "diabetes,high blood sugar,cold,infection,high cholesterol,indigestion"),
    ("Cardamom", "nausea,indigestion,bad breath,cough,cold,high blood pressure,anxiety"),
    ("Peppermint", "headache,nausea,indigestion,bloating,stress,cold,sinus"),
    ("Chamomile", "insomnia,anxiety,stress,indigestion,inflammation,skin rash,cold"),
    ("Fenugreek", "diabetes,high cholesterol,low milk production,hair fall,obesity,joint pain"),
    ("Black Seed (Kalonji)", "asthma,allergy,high blood pressure,diabetes,immunity,headache,joint pain"),
]

MEDICINE_INFO = {
    "Tulsi (Holy Basil)": {
        "description": "The 'Queen of Herbs' in Ayurveda. A sacred plant with powerful adaptogenic and antimicrobial properties.",
        "dosage": "2-3 fresh leaves daily or 1 tsp dried powder with honey",
        "benefits": ["Boosts immunity", "Relieves respiratory issues", "Reduces stress", "Anti-inflammatory"],
        "precautions": "Avoid during pregnancy. May interact with blood-thinning medications.",
        "category": "Adaptogen / Immunomodulator"
    },
    "Ashwagandha": {
        "description": "One of the most powerful adaptogenic herbs in Ayurveda, known for restoring vitality.",
        "dosage": "300-500mg supplement or 1 tsp powder in warm milk twice daily",
        "benefits": ["Reduces stress & anxiety", "Improves strength", "Enhances sleep", "Boosts testosterone"],
        "precautions": "Avoid during pregnancy. Not for hyperthyroid patients.",
        "category": "Adaptogen / Nervine Tonic"
    },
    "Turmeric": {
        "description": "The golden spice with curcumin — one of nature's most potent anti-inflammatory compounds.",
        "dosage": "1/2 tsp powder with black pepper in warm milk (golden milk) daily",
        "benefits": ["Powerful anti-inflammatory", "Antioxidant", "Joint health", "Liver support"],
        "precautions": "High doses may cause stomach upset. Avoid with blood thinners.",
        "category": "Anti-inflammatory / Antioxidant"
    },
    "Ginger": {
        "description": "A universal remedy — warming, carminative, and antinausea herb used worldwide.",
        "dosage": "1-2 inch fresh ginger in tea or 1 tsp dry powder twice daily",
        "benefits": ["Relieves nausea", "Aids digestion", "Anti-inflammatory", "Immune support"],
        "precautions": "Avoid large doses with blood thinners. May increase bleeding risk.",
        "category": "Digestive / Anti-nausea"
    },
    "Neem": {
        "description": "The 'Village Pharmacy' of India — antibacterial, antifungal, and blood purifying.",
        "dosage": "Neem leaf powder 500mg twice daily or 5-10 fresh leaves",
        "benefits": ["Purifies blood", "Treats skin conditions", "Antifungal", "Controls blood sugar"],
        "precautions": "Not for pregnant women or children under 12 in large doses.",
        "category": "Antibacterial / Blood Purifier"
    },
    "Amla (Indian Gooseberry)": {
        "description": "The richest natural source of Vitamin C — a cornerstone of Ayurvedic rejuvenation.",
        "dosage": "1-2 fresh amla or 1 tsp amla powder daily",
        "benefits": ["Highest Vitamin C source", "Hair growth", "Immunity booster", "Digestive health"],
        "precautions": "May lower blood sugar. Use cautiously with diabetes medication.",
        "category": "Rasayana / Immunomodulator"
    },
    "Brahmi": {
        "description": "The brain herb — enhances cognitive function, memory, and reduces anxiety.",
        "dosage": "300mg extract or 1 tsp powder with ghee twice daily",
        "benefits": ["Memory enhancement", "Reduces anxiety", "Neuroprotective", "Better focus"],
        "precautions": "May cause drowsiness. Avoid with sedatives.",
        "category": "Nootropic / Nervine"
    },
    "Triphala": {
        "description": "The classic three-fruit formula (Amla, Bibhitaki, Haritaki) for complete body cleansing.",
        "dosage": "1 tsp powder in warm water before bed",
        "benefits": ["Gentle laxative", "Detoxification", "Eye health", "Digestive balance"],
        "precautions": "Not during pregnancy. May cause loose stools initially.",
        "category": "Digestive / Detox"
    },
    "Giloy (Guduchi)": {
        "description": "The 'Amrit' (nectar) of Ayurveda — a miraculous immunity-boosting climber.",
        "dosage": "1-2 tsp juice or 500mg powder twice daily",
        "benefits": ["Fever management", "Immunity boost", "Anti-diabetic", "Anti-arthritic"],
        "precautions": "Monitor blood sugar levels. May potentiate immunosuppressants.",
        "category": "Immunomodulator / Antipyretic"
    },
    "Shatavari": {
        "description": "The female tonic of Ayurveda — supports hormonal health and reproductive wellness.",
        "dosage": "1-2 tsp powder with warm milk twice daily",
        "benefits": ["Hormonal balance", "Menstrual health", "Lactation support", "Adaptogenic"],
        "precautions": "Avoid with estrogen-sensitive conditions.",
        "category": "Female Tonic / Adaptogen"
    },
    "Mulethi (Licorice)": {
        "description": "The sweet root with remarkable respiratory and gastrointestinal healing powers.",
        "dosage": "1-2g powder or tea from root twice daily",
        "benefits": ["Soothes throat", "Ulcer healing", "Liver protection", "Anti-inflammatory"],
        "precautions": "Avoid with high blood pressure. Don't use for more than 4 weeks continuously.",
        "category": "Respiratory / Gastrointestinal"
    },
    "Arjuna": {
        "description": "The heart herb — strengthens cardiac muscles and supports cardiovascular health.",
        "dosage": "500mg bark powder twice daily with warm milk",
        "benefits": ["Heart strengthening", "Lowers blood pressure", "Cholesterol management", "Cardioprotective"],
        "precautions": "Consult doctor if on heart medications.",
        "category": "Cardiovascular / Cardiotonic"
    },
    "Moringa": {
        "description": "The 'Miracle Tree' — packed with vitamins, minerals and amino acids.",
        "dosage": "1-2 tsp leaf powder or capsule daily",
        "benefits": ["Nutrient powerhouse", "Anti-inflammatory", "Blood sugar control", "Energy boost"],
        "precautions": "Avoid in pregnancy (may cause contractions).",
        "category": "Nutritive / Anti-inflammatory"
    },
    "Fennel Seeds": {
        "description": "The digestive superstar — carminative seeds that soothe the gut and freshen breath.",
        "dosage": "1 tsp seeds after meals or as tea",
        "benefits": ["Relieves gas/bloating", "Freshens breath", "Digestive aid", "Antispasmodic"],
        "precautions": "Large amounts may cause hormonal effects.",
        "category": "Carminative / Digestive"
    },
    "Cinnamon": {
        "description": "The sweet spice that regulates blood sugar and fights infections naturally.",
        "dosage": "1/2 tsp powder daily in food or tea",
        "benefits": ["Blood sugar control", "Antimicrobial", "Cholesterol reduction", "Antioxidant"],
        "precautions": "Ceylon cinnamon preferred. Cassia cinnamon in high doses may harm liver.",
        "category": "Antidiabetic / Antimicrobial"
    },
    "Cardamom": {
        "description": "The queen of spices — aromatic and healing for digestion and respiratory health.",
        "dosage": "2-3 pods in tea or 1/4 tsp powder twice daily",
        "benefits": ["Digestive aid", "Breath freshener", "Blood pressure regulation", "Antioxidant"],
        "precautions": "Generally safe. High doses may lower blood pressure excessively.",
        "category": "Digestive / Aromatic"
    },
    "Peppermint": {
        "description": "The cooling herb with menthol that provides instant relief from headaches and nausea.",
        "dosage": "Tea from leaves or 1-2 drops essential oil applied topically for headache",
        "benefits": ["Headache relief", "Digestive comfort", "Cooling effect", "Decongestant"],
        "precautions": "Don't apply near eyes. Avoid in infants.",
        "category": "Analgesic / Carminative"
    },
    "Chamomile": {
        "description": "The calming daisy — nature's gentle sedative for sleep and anxiety.",
        "dosage": "1-2 cups chamomile tea daily, especially before bed",
        "benefits": ["Sleep promotion", "Anxiety relief", "Anti-inflammatory", "Skin soothing"],
        "precautions": "Avoid if allergic to ragweed. May interact with blood thinners.",
        "category": "Sedative / Anxiolytic"
    },
    "Fenugreek": {
        "description": "The ancient seed with bitter wisdom — regulates blood sugar and hormonal health.",
        "dosage": "1-2 tsp soaked seeds daily or 1g extract",
        "benefits": ["Blood sugar control", "Cholesterol reduction", "Lactation support", "Anti-inflammatory"],
        "precautions": "May lower blood sugar too much with medication. Avoid in pregnancy.",
        "category": "Antidiabetic / Hormonal"
    },
    "Black Seed (Kalonji)": {
        "description": "'A remedy for all diseases except death' — the prophetic medicine of Islam and Unani.",
        "dosage": "1 tsp of seeds or oil daily in honey",
        "benefits": ["Immune booster", "Allergy relief", "Asthma management", "Anti-inflammatory"],
        "precautions": "Avoid high doses in pregnancy. May lower blood pressure.",
        "category": "Immunomodulator / Anti-allergic"
    },
}

# ─── Build Training Dataset ─────────────────────────────────────────────────
ALL_SYMPTOMS = set()
rows = []
for medicine, symptoms in DATA:
    for symptom in symptoms.split(","):
        ALL_SYMPTOMS.add(symptom.strip())

ALL_SYMPTOMS = sorted(ALL_SYMPTOMS)
print(f"Total unique symptoms: {len(ALL_SYMPTOMS)}")
print(f"Total medicines: {len(DATA)}")

# Build feature matrix
X = []
y = []
for medicine, symptoms in DATA:
    symptom_list = [s.strip() for s in symptoms.split(",")]
    # Create feature vector (one-hot)
    features = [1 if s in symptom_list else 0 for s in ALL_SYMPTOMS]
    X.append(features)
    y.append(medicine)
    
    # Augment: add single-symptom rows for better prediction
    for s in symptom_list:
        single_features = [1 if sym == s else 0 for sym in ALL_SYMPTOMS]
        X.append(single_features)
        y.append(medicine)

X = np.array(X)
y = np.array(y)

# ─── Train Model ────────────────────────────────────────────────────────────
clf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
clf.fit(X, y)
print(f"Model trained! Score: {clf.score(X, y):.2f}")

# ─── Save Model & Data ──────────────────────────────────────────────────────
with open("model/model.pkl", "wb") as f:
    pickle.dump(clf, f)

with open("model/symptoms.json", "w") as f:
    json.dump(ALL_SYMPTOMS, f)

with open("model/medicines.json", "w") as f:
    json.dump(MEDICINE_INFO, f, indent=2)

print("✅ Model and data saved successfully!")
print(f"Symptoms list: {ALL_SYMPTOMS[:10]}...")
