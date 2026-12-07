import os

FILENAME = "student_marks.txt"

if not os.path.exists(FILENAME):
    with open(FILENAME, "w") as f:
        f.write("Aman,85\n")
        f.write("Riya,92\n")
        f.write("Karan,78\n")

def store_student(filename, name, marks):
    with open(filename, "a") as f:
        f.write(name + "," + str(marks) + "\n")
    print("[SUCCESS] Record for '" + name + "' (" + str(marks) + " marks) stored successfully.")

def display_and_calculate_average(filename):
    if not os.path.exists(filename):
        print("Error: Student marks file not found.")
        return

    records = []
    marks_list = []

    with open(filename, "r") as f:
        for line in f:
            clean_line = line.strip()
            if clean_line and "," in clean_line:
                parts = clean_line.split(",")
                student_name = parts[0].strip()
                student_marks = int(parts[1].strip())
                records.append((student_name, student_marks))
                marks_list.append(student_marks)

    if not records:
        print("No student records found.")
        return

    total_marks = sum(marks_list)
    average = total_marks / len(marks_list)

    print("========== STUDENT MARKS LEDGER ==========")
    print("No.  Student Name       Marks Obtained")
    print("------------------------------------------")
    for idx in range(len(records)):
        s_name, s_marks = records[idx]
        print(str(idx + 1).ljust(5) + s_name.ljust(19) + str(s_marks))
    print("------------------------------------------")
    print("Total Students : " + str(len(records)))
    print("Total Marks    : " + str(total_marks))
    print("Class Average  : " + "{:.2f}".format(average))
    print("==========================================")

def main():
    print("=========================================")
    print("     STUDENT MARKS FILE HANDLING TOOL")
    print("=========================================")

    while True:
        print("\nSelect an operation:")
        print("1. Display Records & Class Average")
        print("2. Add & Store Student Marks")
        print("3. Exit")

        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            display_and_calculate_average(FILENAME)

        elif choice == "2":
            name = input("Enter Student Name: ").strip()
            marks_raw = input("Enter Marks (0-100): ").strip()
            if not name:
                print("Error: Student name cannot be empty.")
            elif not marks_raw.isdigit():
                print("Error: Marks must be a valid integer between 0 and 100.")
            else:
                marks = int(marks_raw)
                if 0 <= marks <= 100:
                    store_student(FILENAME, name, marks)
                else:
                    print("Error: Marks must be between 0 and 100.")

        elif choice == "3":
            print("Thank you for using Student Marks Tool. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 3.")

if __name__ == "__main__":
    main()
