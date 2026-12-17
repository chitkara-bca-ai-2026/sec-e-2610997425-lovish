import numpy as np


def main():
    banner = "SCIENTIFIC DATA PROCESSING TOOL"
    print("=" * len(banner))
    print(banner)
    print("=" * len(banner))
    print()

    count = int(input("How many readings do you want to enter? "))
    raw_readings = []

    for i in range(1, count + 1):
        value = float(input(f"Enter reading {i}: "))
        raw_readings.append(value)

    readings = np.array(raw_readings, dtype=np.float64)
    baseline = np.zeros(count, dtype=np.float64)

    print()
    print("--- Array Details ---")
    print(f"Original Readings : {readings}")
    print(f"Dimensions (ndim) : {readings.ndim}")
    print(f"Shape             : {readings.shape}")
    print(f"Total Items (size): {readings.size}")
    print(f"Data Type (dtype) : {readings.dtype}")
    print(f"Baseline (Zeros)  : {baseline}")
    print()

    print("--- Adjust Readings ---")
    offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
    factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

    added_readings = readings + offset
    scaled_readings = readings * factor

    print()
    print("--- Adjusted Arrays ---")
    print(f"After adding {offset}  : {added_readings}")
    print(f"After multiplying by {factor}: {scaled_readings}")


if __name__ == "__main__":
    main()
