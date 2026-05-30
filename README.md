# AI-Driven Threat Anticipation System

An unsupervised machine learning system that detects anomalous user behaviour in enterprise environments and generates real-time threat alerts with risk scoring and explainability.

---

## Overview

Traditional rule-based security systems miss unknown threats. This project uses **Isolation Forest**, an unsupervised ML algorithm, to learn normal user behaviour patterns and automatically flag deviations — without needing labelled attack data.

The system processes raw user activity logs, engineers behavioural features, trains an anomaly detection model, and produces a final threat report with risk levels (LOW / MEDIUM / HIGH) and human-readable explanations.

---

## Pipeline

```
user_activity_logs.csv
        ↓
AIH2526_CSV.py          → Feature Engineering
        ↓
user_activity_features.csv
        ↓
AIH2526_AiLearns.py     → Isolation Forest Training
        ↓
threat_detection_output.csv
        ↓
AIH2526_FinishingTouch.py → Risk Scoring + Explanation Engine
        ↓
final_threat_report.csv
        ↓
AIH2526_AiPresents.py   → Real-time Tkinter Alert Popups
```

---

## Features

- **Synthetic Log Generation** — Simulates realistic enterprise user activity with injected anomalies (~5% contamination rate)
- **Feature Engineering** — Detects new IP addresses, new devices, after-hours access, sensitive file access frequency, and login frequency spikes
- **Unsupervised Anomaly Detection** — Isolation Forest model trained on normalized behavioural features using StandardScaler
- **Risk Scoring Engine** — Assigns weighted risk scores (0–100) based on anomaly severity
- **Explainability Layer** — Generates human-readable reasons for each flagged threat
- **Real-time Alert System** — Tkinter GUI popups for MEDIUM and HIGH risk threats

---

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3 |
| ML Model | scikit-learn (Isolation Forest) |
| Data Processing | Pandas, NumPy |
| Feature Scaling | StandardScaler |
| Alert UI | Tkinter |
| Data Format | CSV |

---

## File Structure

| File | Purpose |
|---|---|
| `AIH2526_CSV.py` | Generates synthetic user activity logs |
| `AIH2526_AiLearns.py` | Feature engineering from raw logs |
| `AIH2526_AiIdentifies.py` | Trains Isolation Forest and predicts anomalies |
| `AIH2526_FinishingTouch.py` | Risk scoring and explanation generation |
| `AIH2526_AiPresents.py` | Real-time GUI alert system |

---

## How to Run

**1. Install dependencies**
```bash
pip install pandas scikit-learn
```

**2. Generate synthetic logs**
```bash
python AIH2526_CSV.py
```

**3. Engineer features**
```bash
python AIH2526_AiLearns.py
```

**4. Train model and detect threats**
```bash
python AIH2526_AiIdentifies.py
```

**5. Generate risk report**
```bash
python AIH2526_FinishingTouch.py
```

**6. Launch alert system**
```bash
python AIH2526_AiPresents.py
```

---

## Sample Output

```
===== MEDIUM & HIGH RISK THREATS =====

User ID     : U3
IP Address  : 45.123.67.89
Location    : Chennai
Risk Level  : HIGH
Reason      : New IP address detected; Access outside office hours; Repeated access to sensitive file
--------------------------------------------------
```

---

## Author

**Shrey Sharma**  
SRMIST — School of Computing  
[GitHub](https://github.com/ShreyZSharma)
