import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# -----------------------------
# Load Feature Data
# -----------------------------
df = pd.read_csv("user_activity_features.csv")

features = [
    "is_new_ip",
    "is_new_device",
    "after_hours",
    "resource_count",
    "access_frequency"
]

X = df[features]

# -----------------------------
# Normalize Features
# -----------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# -----------------------------
# Train Isolation Forest
# -----------------------------
model = IsolationForest(
    n_estimators=100,
    contamination=0.05,  # assume ~5% anomalies
    random_state=42
)

model.fit(X_scaled)

# -----------------------------
# Predict Anomalies
# -----------------------------
df["anomaly_score"] = model.decision_function(X_scaled)
df["anomaly_flag"] = model.predict(X_scaled)

# Convert predictions:
# -1 → anomaly, 1 → normal
df["anomaly_flag"] = df["anomaly_flag"].map({1: 0, -1: 1})

# -----------------------------
# Save Results
# -----------------------------
df.to_csv("threat_detection_output.csv", index=False)

print("AI training complete.")
print("Threat detection results saved to threat_detection_output.csv")
