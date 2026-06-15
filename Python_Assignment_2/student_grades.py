student_grades = {}

while True:
    print("\n1. Add Student")
    print("2. Update Grade")
    print("3. View Grades")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter grade: ")
        student_grades[name] = grade
        print("Student added successfully.")

    elif choice == "2":
        name = input("Enter student name: ")

        if name in student_grades:
            grade = input("Enter new grade: ")
            student_grades[name] = grade
            print("Grade updated successfully.")
        else:
            print("Student not found.")

    elif choice == "3":
        print("\nStudent Grades:")
        for name, grade in student_grades.items():
            print(name, ":", grade)

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")