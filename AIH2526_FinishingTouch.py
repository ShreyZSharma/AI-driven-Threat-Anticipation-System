import pandas as pd
import tkinter as tk
from tkinter import messagebox
import time

# Load final threat report
df = pd.read_csv("final_threat_report.csv")

# Filter MEDIUM and HIGH threats
alerts = df[df["risk_level"].isin(["MEDIUM", "HIGH"])]

# Initialize popup window
root = tk.Tk()
root.withdraw()  # hide main window

for _, row in alerts.iterrows():
    alert_message = (
        f"USER ID: {row['user_id']}\n"
        f"IP ADDRESS: {row['ip_address']}\n"
        f"LOCATION: {row['location']}\n"
        f"RISK LEVEL: {row['risk_level']}\n\n"
        f"REASON:\n{row['explanation']}"
    )

    if row["risk_level"] == "HIGH":
        messagebox.showerror("🚨 HIGH RISK THREAT DETECTED", alert_message)
    else:
        messagebox.showwarning("⚠️ MEDIUM RISK THREAT DETECTED", alert_message)

    time.sleep(1)  # simulate real-time delay

root.destroy()
