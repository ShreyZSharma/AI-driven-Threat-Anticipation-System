import pandas as pd

# Load the CSV
df = pd.read_csv("user_activity_logs.csv")

# Sort by user and timestamp
df['timestamp'] = pd.to_datetime(df['timestamp'])
df.sort_values(by=['user_id', 'timestamp'], inplace=True)

# Initialize features
df['is_new_ip'] = 0
df['is_new_device'] = 0
df['after_hours'] = 0

# Track seen IPs and devices for each user
user_ips = {}
user_devices = {}

for idx, row in df.iterrows():
    user = row['user_id']
    ip = row['ip_address']
    device = row['device']
    hour = row['login_hour']

    # New IP
    if user not in user_ips:
        user_ips[user] = set([ip])
    else:
        if ip not in user_ips[user]:
            df.at[idx, 'is_new_ip'] = 1
            user_ips[user].add(ip)

    # New Device
    if user not in user_devices:
        user_devices[user] = set([device])
    else:
        if device not in user_devices[user]:
            df.at[idx, 'is_new_device'] = 1
            user_devices[user].add(device)

    # After hours
    if hour < 9 or hour >= 18:
        df.at[idx, 'after_hours'] = 1

# Resource rarity (number of times user accessed this file)
df['resource_count'] = df.groupby(['user_id', 'resource'])['resource'].transform('count')

# Access frequency (events in last 1 hour for same user)
df['access_frequency'] = 0
for user, group in df.groupby('user_id'):
    times = group['timestamp'].tolist()
    freqs = []
    for i, t in enumerate(times):
        count = sum([1 for prev in times[:i] if (t - prev).total_seconds() <= 3600])
        freqs.append(count)
    df.loc[group.index, 'access_frequency'] = freqs

# Save processed features
df.to_csv("user_activity_features.csv", index=False)
print("Feature engineering complete: user_activity_features.csv")
