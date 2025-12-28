import random
import pandas as pd
from datetime import datetime, timedelta

# -----------------------------
# Configuration
# -----------------------------
NUM_USERS = 10
DAYS = 3
EVENTS_PER_USER_PER_DAY = 30

OFFICE_HOURS = range(9, 18)
FILES = ["report.docx", "payroll.xlsx", "design.pdf", "source_code.zip"]
LOCATIONS = ["Bangalore", "Chennai", "Hyderabad"]
ACTIONS = ["file_access"]

# -----------------------------
# Helper Functions
# -----------------------------
def random_internal_ip():
    """Generate a normal internal IP for baseline behavior"""
    return f"192.168.{random.randint(0, 1)}.{random.randint(1, 254)}"

def random_external_ip():
    """Generate an unusual external IP to simulate anomalies"""
    return f"{random.randint(20, 80)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}"

def random_device():
    """Random device type for baseline and anomaly simulation"""
    return random.choice(["Windows-Laptop", "MacBook", "Linux-Workstation"])

# -----------------------------
# Data Generation
# -----------------------------
data = []
event_id = 1
start_date = datetime.now() - timedelta(days=DAYS)

users = {}

# Initialize users with baseline behavior
for i in range(NUM_USERS):
    user_id = f"U{i+1}"
    users[user_id] = {
        "ip": random_internal_ip(),
        "device": random_device(),
        "location": random.choice(LOCATIONS)
    }

# Generate events for each user over multiple days
for day in range(DAYS):
    for user_id, profile in users.items():
        for _ in range(EVENTS_PER_USER_PER_DAY):
            # Base timestamp during office hours
            timestamp = start_date + timedelta(
                days=day,
                hours=random.choice(OFFICE_HOURS),
                minutes=random.randint(0, 59)
            )

            # Start with baseline values
            ip = profile["ip"]
            device = profile["device"]
            resource = random.choice(FILES)

            # -----------------------------
            # Inject anomalies (5% chance each)
            # -----------------------------
            if random.random() < 0.05:
                ip = random_external_ip()  # new IP anomaly
            if random.random() < 0.05:
                device = random_device()   # new device anomaly
            if random.random() < 0.05:
                timestamp = timestamp.replace(hour=random.choice([0,1,2,22,23]))  # after-hours
            if random.random() < 0.05:
                resource = "payroll.xlsx"  # sensitive file spike

            # Add event to dataset
            data.append([
                event_id,
                user_id,
                timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                timestamp.hour,
                ip,
                device,
                profile["location"],
                "file_access",
                resource
            ])
            event_id += 1

# -----------------------------
# Create DataFrame & Save CSV
# -----------------------------
columns = [
    "event_id",
    "user_id",
    "timestamp",
    "login_hour",
    "ip_address",
    "device",
    "location",
    "action_type",
    "resource"
]

df = pd.DataFrame(data, columns=columns)
df.to_csv("user_activity_logs.csv", index=False)

print("Synthetic log data generated: user_activity_logs.csv")

