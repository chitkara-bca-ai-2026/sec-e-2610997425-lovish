import pandas as pd


def run_sales_analysis():
    print("=" * 48)
    print("SALES DATA ANALYSIS".center(48))
    print("=" * 48)

    df = pd.read_csv("sales_data.csv")

    print("\n--- 1. All Sales Transactions ---")
    print(df.to_string(index=False))

    print(f"\nDataset Shape: {df.shape}")
    print("First 5 Rows :")
    print(df.head().to_string(index=False))

    min_amt = float(input("\nEnter minimum amount to filter: "))
    high_value = df[df["Amount"] >= min_amt]

    print(f"\n--- 2. Transactions with Amount >= {min_amt:.2f} ---")
    if high_value.empty:
        print("No matching transactions found.")
    else:
        print(high_value.to_string(index=False))
    print(f"Total Matching Records: {len(high_value)}")

    city = input("\nEnter City name to filter: ").strip()
    city_and_amt = df[
        (df["City"].str.lower() == city.lower()) & (df["Amount"] >= min_amt)
    ]

    print(f"\n--- 3. Transactions in '{city}' with Amount >= {min_amt:.2f} ---")
    if city_and_amt.empty:
        print("No matching transactions found.")
    else:
        print(city_and_amt.to_string(index=False))
    print(f"Total Matching Records: {len(city_and_amt)}")


if __name__ == "__main__":
    run_sales_analysis()