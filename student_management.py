"""
=====================================================
        STUDENT MANAGEMENT SYSTEM (Console App)
=====================================================
A simple, beginner-friendly program to manage student
records using a Python dictionary as storage.

Features:
1. Add Student
2. View Students
3. Delete Student
4. Search Student
5. Update Student
6. Duplicate Roll Number prevention
7. Input validation
8. Exception handling
=====================================================
"""

# ---------------------------------------------------
# GLOBAL DATA STORAGE
# ---------------------------------------------------
# We store all students in a dictionary.
# Key   -> Roll Number (string)
# Value -> Dictionary with 'name' and 'age'
students = {}


# ---------------------------------------------------
# HELPER FUNCTIONS (for input validation)
# ---------------------------------------------------

def get_valid_roll_number(prompt="Enter Roll Number: "):
    """
    Keeps asking the user until a valid (non-empty,
    numeric) roll number is entered. Returns it as a string.
    """
    while True:
        roll_no = input(prompt).strip()
        if not roll_no:
            print("❌ Roll number cannot be empty. Try again.")
        elif not roll_no.isdigit():
            print("❌ Roll number must contain digits only. Try again.")
        else:
            return roll_no


def get_valid_name(prompt="Enter Student Name: "):
    """
    Keeps asking the user until a valid (non-empty,
    alphabet-only) name is entered.
    """
    while True:
        name = input(prompt).strip()
        if not name:
            print("❌ Name cannot be empty. Try again.")
        elif not all(part.isalpha() for part in name.split()):
            print("❌ Name should contain only letters. Try again.")
        else:
            return name.title()


def get_valid_age(prompt="Enter Student Age: "):
    """
    Keeps asking the user until a valid age (integer
    between 1 and 100) is entered.
    """
    while True:
        age_input = input(prompt).strip()
        try:
            age = int(age_input)
            if age <= 0 or age > 100:
                print("❌ Age must be between 1 and 100. Try again.")
            else:
                return age
        except ValueError:
            print("❌ Age must be a whole number. Try again.")


# ---------------------------------------------------
# CORE FEATURE FUNCTIONS
# ---------------------------------------------------

def add_student():
    """Add a new student after checking for duplicate roll numbers."""
    print("\n--- Add Student ---")
    try:
        roll_no = get_valid_roll_number()

        # Prevent duplicate roll numbers
        if roll_no in students:
            print(f"❌ Roll Number '{roll_no}' already exists. "
                  f"Please use a different one.")
            return

        name = get_valid_name()
        age = get_valid_age()

        students[roll_no] = {"name": name, "age": age}
        print(f"✅ Student '{name}' added successfully with Roll No {roll_no}.")

    except Exception as e:
        print(f"⚠️ An unexpected error occurred while adding student: {e}")


def view_students():
    """Display all students in a clean table format."""
    print("\n--- View Students ---")
    try:
        if not students:
            print("ℹ️ No student records found.")
            return

        print(f"{'Roll No':<10}{'Name':<20}{'Age':<5}")
        print("-" * 35)
        for roll_no, info in students.items():
            print(f"{roll_no:<10}{info['name']:<20}{info['age']:<5}")

    except Exception as e:
        print(f"⚠️ An unexpected error occurred while viewing students: {e}")


def search_student():
    """Search for a student by roll number."""
    print("\n--- Search Student ---")
    try:
        roll_no = get_valid_roll_number("Enter Roll Number to search: ")

        if roll_no in students:
            info = students[roll_no]
            print(f"✅ Student Found -> Roll No: {roll_no}, "
                  f"Name: {info['name']}, Age: {info['age']}")
        else:
            print(f"❌ No student found with Roll Number '{roll_no}'.")

    except Exception as e:
        print(f"⚠️ An unexpected error occurred while searching: {e}")


def update_student():
    """Update an existing student's name and/or age."""
    print("\n--- Update Student ---")
    try:
        roll_no = get_valid_roll_number("Enter Roll Number to update: ")

        if roll_no not in students:
            print(f"❌ No student found with Roll Number '{roll_no}'.")
            return

        print(f"Current Details -> Name: {students[roll_no]['name']}, "
              f"Age: {students[roll_no]['age']}")

        # Let the user choose to keep old values by pressing Enter
        new_name = input("Enter new name (leave blank to keep current): ").strip()
        if new_name:
            if not all(part.isalpha() for part in new_name.split()):
                print("❌ Invalid name. Update cancelled for name field.")
            else:
                students[roll_no]["name"] = new_name.title()

        new_age = input("Enter new age (leave blank to keep current): ").strip()
        if new_age:
            if new_age.isdigit() and 0 < int(new_age) <= 100:
                students[roll_no]["age"] = int(new_age)
            else:
                print("❌ Invalid age. Update cancelled for age field.")

        print(f"✅ Student with Roll No {roll_no} updated successfully.")

    except Exception as e:
        print(f"⚠️ An unexpected error occurred while updating student: {e}")


def delete_student():
    """Delete a student record by roll number."""
    print("\n--- Delete Student ---")
    try:
        roll_no = get_valid_roll_number("Enter Roll Number to delete: ")

        if roll_no in students:
            confirm = input(f"Are you sure you want to delete Roll No "
                             f"{roll_no}? (y/n): ").strip().lower()
            if confirm == "y":
                del students[roll_no]
                print(f"✅ Student with Roll No {roll_no} deleted successfully.")
            else:
                print("ℹ️ Deletion cancelled.")
        else:
            print(f"❌ No student found with Roll Number '{roll_no}'.")

    except Exception as e:
        print(f"⚠️ An unexpected error occurred while deleting student: {e}")


# ---------------------------------------------------
# MENU FUNCTIONS
# ---------------------------------------------------

def display_menu():
    """Print the main menu options in a clean format."""
    print("\n" + "=" * 40)
    print("       STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print(" 1. Add Student")
    print(" 2. View Students")
    print(" 3. Delete Student")
    print(" 4. Search Student")
    print(" 5. Update Student")
    print(" 6. Exit")
    print("=" * 40)


def get_menu_choice():
    """Validate that the user enters a number between 1 and 6."""
    choice = input("Enter your choice (1-6): ").strip()
    if choice.isdigit() and 1 <= int(choice) <= 6:
        return int(choice)
    print("❌ Invalid choice. Please enter a number between 1 and 6.")
    return None


def main():
    """Main program loop that drives the menu and features."""
    print("Welcome to the Student Management System!")

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice is None:
            continue  # Ask again if invalid input

        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            delete_student()
        elif choice == 4:
            search_student()
        elif choice == 5:
            update_student()
        elif choice == 6:
            print("\n👋 Exiting Student Management System. Goodbye!")
            break


# ---------------------------------------------------
# PROGRAM ENTRY POINT
# ---------------------------------------------------
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted by user. Exiting safely.")
    except Exception as e:
        print(f"⚠️ A critical error occurred: {e}")