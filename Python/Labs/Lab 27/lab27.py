import numpy as np


def run_analysis():
    print("=" * 48)
    print("DATA ANALYSIS & VARIATION TOOL".center(48))
    print("=" * 48)

    count = int(input("\nHow many values do you want to analyze? "))

    raw_values = []
    for index in range(1, count + 1):
        entry = float(input(f"Enter value {index}: "))
        raw_values.append(entry)

    data = np.array(raw_values, dtype=np.float64)

    total = np.sum(data)
    mean_val = np.mean(data)
    min_val = np.min(data)
    max_val = np.max(data)
    variance_val = np.var(data)
    std_dev_val = np.std(data)

    if std_dev_val < 10:
        spread_note = "Low variation (values stay close to the mean)"
    else:
        spread_note = "High variation (values are widely spread out)"

    above_mean = data[data > mean_val]

    print("\n--- Dataset Summary ---")
    print(f"Values Entered : {data}")
    print(f"Total Count    : {data.size}")
    print(f"Sum            : {total:.2f}")
    print(f"Mean (Average) : {mean_val:.2f}")
    print(f"Minimum        : {min_val:.2f}")
    print(f"Maximum        : {max_val:.2f}")

    print("\n--- Spread & Variation Measures ---")
    print(f"Variance (var) : {variance_val:.2f}")
    print(f"Std Deviation (std): {std_dev_val:.2f}")
    print(f"Spread Insight : {spread_note}")

    print("\n--- Values Above Mean ---")
    print(f"Above-Mean Values : {above_mean}")
    print(f"Count Above Mean  : {above_mean.size}")


if __name__ == "__main__":
    run_analysis()