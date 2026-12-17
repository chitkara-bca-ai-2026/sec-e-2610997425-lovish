students = {
    101: {"Name": "Aman", "Branch": "BCA AI", "Sem": 2, "Marks": [85, 90, 78]},
    102: {"Name": "Riya", "Branch": "BCA AI", "Sem": 1, "Marks": [92, 88, 95]},
    103: {"Name": "Karan", "Branch": "BCA AI", "Sem": 2, "Marks": [76, 81, 79]},
    104: {"Name": "Simran", "Branch": "BCA AI", "Sem": 1, "Marks": [88, 91, 84]}
}

while True:
    print("\nSelect an operation:")
    print("1. View All Students")
    print("2. Search Student by Roll Number")
    print("3. Register New Student")
    print("4. Update Student Details")
    print("5. View Academic Performance")
    print("6. Delete Student Record")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ").strip()

    if choice == "1":
        print("\n--- Enrolled Student Records ---")
        for roll, info in students.items():
            print("Roll No: " + str(roll) + " | Name: " + info["Name"] + " | Branch: " + info["Branch"] + " | Sem: " + str(info["Sem"]) + " | Marks: " + str(info["Marks"]))
        print("Total Enrolled Students:", len(students))

    elif choice == "2":
        roll = int(input("Enter Roll Number to search: "))
        student = students.get(roll)
        if student:
            print("Roll No: " + str(roll) + " | Name: " + student["Name"] + " | Branch: " + student["Branch"] + " | Sem: " + str(student["Sem"]) + " | Marks: " + str(student["Marks"]))
        else:
            print("Student record not found.")

    elif choice == "3":
        roll = int(input("Enter new Roll Number: "))
        if roll in students:
            print("Error: Roll Number already exists.")
        else:
            name = input("Enter Student Name: ")
            branch = input("Enter Branch: ")
            sem = int(input("Enter Semester: "))
            m1 = int(input("Enter Marks for Subject 1: "))
            m2 = int(input("Enter Marks for Subject 2: "))
            m3 = int(input("Enter Marks for Subject 3: "))
            students[roll] = {"Name": name, "Branch": branch, "Sem": sem, "Marks": [m1, m2, m3]}
            print("Student '" + name + "' registered successfully.")

    elif choice == "4":
        roll = int(input("Enter Roll Number to update: "))
        if roll in students:
            field = input("Enter field to update (Branch/Semester): ").strip().lower()
            if field == "branch":
                students[roll]["Branch"] = input("Enter new Branch: ")
                print("Branch updated successfully.")
            elif field == "semester":
                students[roll]["Sem"] = int(input("Enter new Semester: "))
                print("Semester updated successfully.")
            else:
                print("Invalid field selected.")
        else:
            print("Student record not found.")

    elif choice == "5":
        roll = int(input("Enter Roll Number for Academic Performance: "))
        student = students.get(roll)
        if student:
            marks = student["Marks"]
            total = sum(marks)
            max_marks = len(marks) * 100
            average = total / len(marks)
            result = "PASS" if average >= 40 else "FAIL"

            print("\n================ ACADEMIC REPORT ================")
            print("Student Name : " + student["Name"] + " (Roll: " + str(roll) + ")")
            print("Subject Marks: " + str(marks))
            print("Total Marks  : " + str(total) + " / " + str(max_marks))
            print("Average Marks: " + "{:.2f}%".format(average))
            print("Final Result : " + result)
            print("=================================================")
        else:
            print("Student record not found.")

    elif choice == "6":
        roll = int(input("Enter Roll Number to delete: "))
        removed = students.pop(roll, None)
        if removed:
            print("\n[SUCCESS] Record for '" + removed["Name"] + "' (Roll No: " + str(roll) + ") deleted successfully.")
        else:
            print("Student record not found.")

    elif choice == "7":
        print("\nThank you for using Student Information System. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 7.")
