from datetime import datetime

# Login Function

def login():
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username == "admin" and password == "Python123":
        print("Login successful.")
        return True
    else:
        print("Login failed.")
        return False

# Capture Student Information

def capture_student():
    student = {}

    student["number"] = input("Enter Student Number: ")
    student["name"] = input("Enter Full Name: ")
    student["course"] = input("Enter Course Name: ")

    student["programming"] = float(input("Enter Programming Mark: "))
    student["database"] = float(input("Enter Database Mark: "))
    student["web"] = float(input("Enter Web Development Mark: "))

    return student

# Calculate Results

def calculate_results(student):
    total = student["programming"] + student["database"] + student["web"]
    average = total / 3

    if average >= 50:
        result = "Competent"
    else:
        result = "Not Yet Competent"

    student["total"] = total
    student["average"] = average
    student["result"] = result

    return student

# Display Results

def display_results(student):
    print("STUDENT RESULTS")
    print("----------------------------")
    print(f"Student Number: {student['number']}")
    print(f"Student Name: {student['name']}")
    print(f"Course: {student['course']}")
    print(f"Programming: {student['programming']}")
    print(f"Database: {student['database']}")
    print(f"Web Development: {student['web']}")
    print(f"Total: {student['total']}")
    print(f"Average: {student['average']:.2f}")
    print(f"Result: {student['result']}")

# Save Results

def save_results(student):
    file = open("student_results.txt", "w")

    file.write(f"Student Number: {student['number']}")
    file.write(f"Student Name: {student['name']}")
    file.write(f"Course: {student['course']}")
    file.write(f"Programming: {student['programming']}")
    file.write(f"Database: {student['database']}")
    file.write(f"Web Development: {student['web']}")
    file.write(f"Total: {student['total']}\n")
    file.write(f"Average: {student['average']:.2f}")
    file.write(f"Result: {student['result']}")
    file.write(f"Date Saved: {datetime.now().strftime('%d %B %Y')}")

    file.close()

    print("Results saved successfully.")


# Read Results

def read_results():
    file = open("student_results.txt", "r")
    print("FILE CONTENTS")
    print("----------------------------")
    print(file.read())
    file.close()

# Display Menu

def display_menu():
    print("STUDENT RESULTS MANAGEMENT SYSTEM")
    print("1. Capture Student Information")
    print("2. Display Student Results")
    print("3. Save Results")
    print("4. Read Results")
    print("5. Exit")

# Main Function

def main():
    if login():

        student = None

        while True:
            display_menu()

            choice = input("Enter your choice: ")

            if choice == "1":
                student = capture_student()
                student = calculate_results(student)

            elif choice == "2":
                if student:
                    display_results(student)
                else:
                    print("No student information available.")

            elif choice == "3":
                if student:
                    save_results(student)
                else:
                    print("No student information to save.")

            elif choice == "4":
                read_results()

            elif choice == "5":
                print("Exiting program...")
                break

            else:
                print("Invalid option. Please try again.")


# Run the program
main()