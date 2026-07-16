# Student Management System - Version 1

students = []

while True:
    print("\n========== Student Management System ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print("\n--- Add Student ---")

        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")
        department = input("Enter Department: ")

        student = {
            "name": name,
            "roll": roll,
            "department": department
        }

        students.append(student)

        print("\n✅ Student Added Successfully!")

    elif choice == "2":
        print("\n========== Student List ==========")

        if len(students) == 0:
            print("No students available.")
        else:
            for i, student in enumerate(students, start=1):
                print(f"\nStudent {i}")
                print(f"Name       : {student['name']}")
                print(f"Roll No    : {student['roll']}")
                print(f"Department : {student['department']}")

    elif choice == "3":
        print("\n--- Delete Student ---")

        roll = input("Enter Roll Number to Delete: ")

        found = False

        for student in students:
            if student["roll"] == roll:
                students.remove(student)
                found = True
                print("\n✅ Student Deleted Successfully!")
                break

        if not found:
            print("\n❌ Student Not Found.")

    elif choice == "4":
        print("\nThank you for using Student Management System.")
        break

    else:
        print("\n❌ Invalid Choice! Please try again.")