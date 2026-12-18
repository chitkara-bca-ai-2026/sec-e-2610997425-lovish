import pandas as pd


def run_stats_analysis():
    print("=" * 48)
    print("STATISTICAL DATA ANALYSIS".center(48))
    print("=" * 48)

    df = pd.read_csv("campus_sales.csv")

    print("\n--- Dataset ---")
    print(df.to_string(index=False))

    print("\n--- Numerical Column Statistics ---")
    for col in ["Units_Sold", "Revenue"]:
        col_mean = df[col].mean()
        col_max = df[col].max()
        col_min = df[col].min()
        print(
            f"{col} -> Mean: {col_mean:.2f} | Max: {col_max} | Min: {col_min}"
        )

    selected = input("\nSelect column (Units_Sold / Revenue): ").strip()

    if selected not in df.columns:
        print(f"Column '{selected}' was not found in the dataset.")
        return

    sel_mean = df[selected].mean()
    sel_max = df[selected].max()
    sel_min = df[selected].min()

    highest_row = df.loc[df[selected].idxmax()]
    lowest_row = df.loc[df[selected].idxmin()]

    print(f"\n--- Summary for '{selected}' ---")
    print(f"Mean Value    : {sel_mean:.2f}")
    print(f"Maximum Value : {sel_max}")
    print(f"Minimum Value : {sel_min}")

    print("\n--- Record with Highest Value ---")
    print(highest_row.to_string())

    print("\n--- Record with Lowest Value ---")
    print(lowest_row.to_string())


if __name__ == "__main__":
    run_stats_analysis()