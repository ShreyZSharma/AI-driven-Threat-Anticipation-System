import pandas as pd

# -----------------------------
# Load AI Output
# -----------------------------
df = pd.read_csv("threat_detection_output.csv")

# -----------------------------
# Risk Level Assignment
# -----------------------------
def assign_risk(score):
    if score < -0.15:
        return "HIGH"
    elif score < -0.05:
        return "MEDIUM"
    else:
        return "LOW"

df["risk_level"] = df["anomaly_score"].apply(assign_risk)

# -----------------------------
# Explanation Engine
# -----------------------------
def explain(row):
    reasons = []
    if row["is_new_ip"] == 1:
        reasons.append("New IP address detected")
    if row["is_new_device"] == 1:
        reasons.append("New device detected")
    if row["after_hours"] == 1:
        reasons.append("Access outside office hours")
    if row["access_frequency"] > 10:
        reasons.append("Unusual access frequency")
    if row["resource_count"] > 5:
        reasons.append("Repeated access to sensitive file")

    if not reasons:
        reasons.append("Behavior within normal limits")

    return "; ".join(reasons)

df["explanation"] = df.apply(explain, axis=1)

# -----------------------------
# Save Final Report
# -----------------------------
df.to_csv("final_threat_report.csv", index=False)

print("\nFinal threat report saved: final_threat_report.csv")

# -----------------------------
# DISPLAY MEDIUM & HIGH THREATS
# -----------------------------
print("\n===== 🚨 MEDIUM & HIGH RISK THREATS =====\n")

alerts = df[df["risk_level"].isin(["MEDIUM", "HIGH"])]

if alerts.empty:
    print("No medium or high risk threats detected.")
else:
    for _, row in alerts.iterrows():
        print(f"User ID     : {row['user_id']}")
        print(f"IP Address  : {row['ip_address']}")
        print(f"Location    : {row['location']}")
        print(f"Risk Level  : {row['risk_level']}")
        print(f"Reason      : {row['explanation']}")
        print("-" * 50)

