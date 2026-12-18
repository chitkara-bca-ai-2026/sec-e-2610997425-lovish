import pandas as pd


def run_system():
    print("=" * 48)
    print("EMPLOYEE RECORD MANAGEMENT SYSTEM".center(48))
    print("=" * 48)

    records = {
        "Emp_ID": [101, 102, 103, 104, 105],
        "Name": ["Aman", "Riya", "Karan", "Neha", "Vikram"],
        "Department": ["IT", "HR", "IT", "Finance", "HR"],
        "Salary": [55000, 48000, 62000, 52000, 46000],
    }

    df = pd.DataFrame(records)

    print("\n--- 1. Employee Table ---")
    print(df.to_string(index=False))

    print("\n--- 2. Basic DataFrame Information ---")
    print(f"Shape (Rows, Columns): {df.shape}")
    print(f"Column Names         : {list(df.columns)}")
    print("\nFirst 3 Rows:")
    print(df.head(3).to_string(index=False))

    avg_salary = df["Salary"].mean()
    max_salary = df["Salary"].max()
    min_salary = df["Salary"].min()

    df["Bonus"] = df["Salary"] * 0.10

    print("\n--- 3. Salary Summary & Bonus Column ---")
    print(f"Average Salary: {avg_salary:.2f}")
    print(f"Highest Salary: {max_salary}")
    print(f"Lowest Salary : {min_salary}")

    print("\nUpdated Table with 10% Bonus:")
    print(df.to_string(index=False))

    dept = input("\nEnter Department to search (IT / HR / Finance): ").strip()
    matches = df[df["Department"].str.lower() == dept.lower()]

    print(f"\n--- Employees in '{dept}' Department ---")
    if matches.empty:
        print("No matching employee records found.")
    else:
        print(matches.to_string(index=False))


if __name__ == "__main__":
    run_system()