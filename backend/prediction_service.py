import numpy as np

def predict_sepsis(data):

    features = np.array([[ 
        data.age,
        data.heart_rate,
        data.blood_pressure,
        data.lactate,
        data.respiratory_rate
    ]])

    # Temporary prediction
    risk = 0.64

    label = "High Risk" if risk > 0.7 else "Low Risk"

    return risk, label