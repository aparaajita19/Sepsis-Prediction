import joblib
from sklearn.ensemble import RandomForestClassifier
import numpy as np
import os

# Create fake training data
X = np.random.rand(100, 5)
y = np.random.randint(0, 2, 100)

model = RandomForestClassifier()
model.fit(X, y)

os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/sepsis_model.pkl")

print("Model created successfully")