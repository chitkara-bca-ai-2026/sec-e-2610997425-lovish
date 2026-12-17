import os
import csv

FILENAME = "students_data.csv"

if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["RollNo", "Name", "Subject", "Marks"])
        writer.writerow(["101", "Aman", "Python", "85"])
        writer.writerow(["102", "Riya", "Python", "92"])
        writer.writerow(["103", "Karan", "Python", "45"])
        writer.writerow(["104", "Neha", "Python", "78"])
        writer.writerow(["105", "Rohit", "Python", "38"])
        writer.writerow(["106", "Pooja", "Python", "62"])

def read_all_students(filename):
    if not os.path.exists(filename):
        print("Error: CSV file not found.")
        return

    print("=============== ALL ENROLLED STUDENTS ===============")
    print("Roll No   Name           Subject        Marks")
    print("-----------------------------------------------------")
    count = 0
    with open(filename, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            count += 1
            print(row["RollNo"].ljust(10) + row["Name"].ljust(15) + row["Subject"].ljust(15) + row["Marks"])
    print("-----------------------------------------------------")
    print("Total Records: " + str(count))

def filter_students_above_threshold(filename, threshold=50):
    if not os.path.exists(filename):
        print("Error: CSV file not found.")
        return

    print("============= STUDENTS WITH MARKS > " + str(threshold) + " ==============")
    print("Roll No   Name           Subject        Marks")
    print("-----------------------------------------------------")
    qualified_count = 0
    with open(filename, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if int(row["Marks"]) > threshold:
                qualified_count += 1
                print(row["RollNo"].ljust(10) + row["Name"].ljust(15) + row["Subject"].ljust(15) + row["Marks"])
    print("-----------------------------------------------------")
    print("Qualified Students Count: " + str(qualified_count))

def main():
    print("=========================================")
    print("     STUDENT RESULT ANALYSIS SYSTEM")
    print("=========================================")

    while True:
        print("\nSelect an operation:")
        print("1. Display All Students from CSV")
        print("2. Filter Students (Marks > 50)")
        print("3. Exit")

        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            read_all_students(FILENAME)

        elif choice == "2":
            filter_students_above_threshold(FILENAME, 50)

        elif choice == "3":
            print("Thank you for using Student Result Analysis System. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 3.")

if __name__ == "__main__":
    main()
