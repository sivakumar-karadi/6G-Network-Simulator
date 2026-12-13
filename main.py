
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. CREATE NETWORK USERS
# ==========================================

number_of_users = 50

# ==========================================
# 2. GENERATE NETWORK DATA
# ==========================================

latency = np.random.uniform(5, 100, number_of_users)

download_speed = np.random.uniform(10, 500, number_of_users)

# ==========================================
# 3. STORE NETWORK DATA
# ==========================================

network_data = pd.DataFrame({
    "User_ID": range(1, number_of_users + 1),
    "Latency_ms": latency,
    "Download_Speed_Mbps": download_speed
})

# ==========================================
# 4. DISPLAY NETWORK INFORMATION
# ==========================================

print("\n===== 5G/6G NETWORK SIMULATION =====")

print(network_data.head(10))

# ==========================================
# 5. CALCULATE NETWORK PERFORMANCE
# ==========================================

average_latency = network_data["Latency_ms"].mean()

average_speed = network_data["Download_Speed_Mbps"].mean()

print("\n===== NETWORK PERFORMANCE =====")

print("Average Latency:", round(average_latency, 2), "ms")

print("Average Download Speed:", round(average_speed, 2), "Mbps")

# ==========================================
# 6. CLASSIFY NETWORK QUALITY
# ==========================================

def classify_latency(latency):

    if latency < 30:
        return "Low"

    elif latency <= 60:
        return "Medium"

    else:
        return "High"


network_data["Network_Quality"] = (
    network_data["Latency_ms"].apply(classify_latency)
)

# ==========================================
# 7. ANALYZE NETWORK QUALITY
# ==========================================

quality_count = network_data["Network_Quality"].value_counts()

print("\n===== NETWORK QUALITY ANALYSIS =====")

print(quality_count)

# ==========================================
# 8. DISPLAY UPDATED NETWORK DATA
# ==========================================

print("\n===== UPDATED NETWORK DATA =====")

print(network_data.head(10))

# ==========================================
# 9. VISUALIZE NETWORK LATENCY
# ==========================================

plt.figure(figsize=(8, 5))

plt.hist(latency, bins=10, edgecolor="black")

plt.title("Network Latency Distribution")

plt.xlabel("Latency (ms)")

plt.ylabel("Number of Users")

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.show()

# ==========================================
# 10. VISUALIZE NETWORK QUALITY
# ==========================================

plt.figure(figsize=(7, 5))

quality_count.reindex(
    ["Low", "Medium", "High"], fill_value=0
).plot(kind="bar", edgecolor="black")

plt.title("Network Quality Classification")

plt.xlabel("Network Quality")

plt.ylabel("Number of Users")

plt.xticks(rotation=0)

plt.tight_layout()

plt.show()
