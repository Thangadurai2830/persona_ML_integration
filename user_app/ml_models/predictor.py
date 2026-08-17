# user_app/ml_models/predictor.py

import numpy as np
import pickle
import os
from django.conf import settings

def predict_cluster(age, gender, income, spending_score):
    # Encode gender
    gender_encoded = 0 if gender.lower() == 'male' else 1

    # Load model (adjust path if needed)
    model_path = os.path.join(settings.BASE_DIR, 'user_app', 'ml_models', 'kmeans_model.pkl')
    with open(model_path, 'rb') as f:
        model = pickle.load(f)

    features = np.array([[age, gender_encoded, income, spending_score]])
    cluster = model.predict(features)[0]
    return cluster
