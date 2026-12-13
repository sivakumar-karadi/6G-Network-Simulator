
# ==========================================
# 6G NETWORK SIMULATOR
# SIMULATED NETWORK OPTIMIZATION ENGINE
# ==========================================

def get_network_recommendations(latency, speed):
    recommendations = []

    # Latency analysis
    if latency > 60:
        recommendations.append(
            "High latency detected: Simulate congestion reduction."
        )
    elif latency > 30:
        recommendations.append(
            "Moderate latency: Simulate routing optimization."
        )
    else:
        recommendations.append(
            "Latency is already within a good range."
        )

    # Download speed analysis
    if speed < 100:
        recommendations.append(
            "Low download speed: Simulate bandwidth allocation."
        )
    elif speed < 200:
        recommendations.append(
            "Moderate download speed: Simulate resource balancing."
        )
    else:
        recommendations.append(
            "Download speed is already good."
        )

    return recommendations


def optimize_network(latency, speed):

    optimized_latency = latency
    optimized_speed = speed

    # Simulated latency optimization
    if latency > 60:
        optimized_latency = latency * 0.80
    elif latency > 30:
        optimized_latency = latency * 0.90

    # Simulated download speed optimization
    if speed < 100:
        optimized_speed = speed * 1.25
    elif speed < 200:
        optimized_speed = speed * 1.10

    # Keep values within simulation limits
    optimized_latency = max(5, optimized_latency)
    optimized_speed = min(500, optimized_speed)

    return optimized_latency, optimized_speed


def main():

    print("=" * 50)
    print("       6G NETWORK OPTIMIZATION ENGINE")
    print("=" * 50)

    print("\nEnter your simulated network values.")

    try:
        latency = float(input("\nEnter Latency (5-100 ms): "))
        speed = float(input("Enter Download Speed (10-500 Mbps): "))

        if not 5 <= latency <= 100:
            print("\nError: Latency must be between 5 and 100 ms.")
            return

        if not 10 <= speed <= 500:
            print("\nError: Speed must be between 10 and 500 Mbps.")
            return

    except ValueError:
        print("\nError: Please enter valid numeric values.")
        return

    print("\n========== NETWORK ANALYSIS ==========")

    print(f"Original Latency: {latency:.2f} ms")
    print(f"Original Download Speed: {speed:.2f} Mbps")

    recommendations = get_network_recommendations(
        latency, speed
    )

    print("\n========== OPTIMIZATION RECOMMENDATIONS ==========")

    for number, recommendation in enumerate(
        recommendations, start=1
    ):
        print(f"{number}. {recommendation}")

    optimized_latency, optimized_speed = optimize_network(
        latency, speed
    )

    print("\n========== OPTIMIZATION RESULTS ==========")

    print(f"Before Latency: {latency:.2f} ms")
    print(f"After Latency:  {optimized_latency:.2f} ms")

    print(f"\nBefore Speed: {speed:.2f} Mbps")
    print(f"After Speed:  {optimized_speed:.2f} Mbps")

    latency_improvement = (
        (latency - optimized_latency) / latency
    ) * 100

    speed_improvement = (
        (optimized_speed - speed) / speed
    ) * 100

    print("\n========== PERFORMANCE IMPROVEMENT ==========")

    print(f"Latency Reduction: {latency_improvement:.2f}%")
    print(f"Download Speed Improvement: {speed_improvement:.2f}%")

    print("\nNOTE:")
    print("These are simulated improvements using rule-based")
    print("calculations. No real network is being modified.")

    print("\nOptimization simulation completed!")


if __name__ == "__main__":
    main()
