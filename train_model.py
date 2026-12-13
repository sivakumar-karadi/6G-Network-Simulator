
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Generate synthetic network data
np.random.seed(42)

number_of_users = 1000

latency = np.random.uniform(5, 100, number_of_users)
download_speed = np.random.uniform(10, 500, number_of_users)

# 2. Assign network quality based on latency and speed
quality = []

for lat, speed in zip(latency, download_speed):
    if lat <= 30 and speed >= 200:
        quality.append("High")
    elif lat <= 60 and speed >= 100:
        quality.append("Medium")
    else:
        quality.append("Low")

# 3. Create dataset
data = pd.DataFrame({
    "Latency_ms": latency,
    "Download_Speed_Mbps": download_speed,
    "Network_Quality": quality
})

print("Dataset Preview:")
print(data.head())

# 4. Separate input features and target
X = data[["Latency_ms", "Download_Speed_Mbps"]]
y = data["Network_Quality"]

# 5. Split data for training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 6. Train Machine Learning model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# 7. Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")
print("\nClassification Report:")
print(classification_report(y_test, predictions))

# 8. Save trained model
import joblib

joblib.dump(model, "network_quality_model.pkl")

print("\nModel saved successfully!")
