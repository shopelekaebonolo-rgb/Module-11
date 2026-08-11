
def login():

    # Ask the user for login details
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username == "admin" and password == "Python123":
        print("Login successful.")
        return True
    else:
        print("Login failed.")
        return False


def capture_student():

    student = {}

    # Capture student details
    student["number"] = input("Enter Student Number: ")
    student["name"] = input("Enter Student Name: ")
    student["surname"] = input("Enter Student Surname: ")
    student["course"] = input("Enter Course Name: ")

    # Capture subject marks
    student["programming"] = float(input("Enter Programming Mark: "))
    student["database"] = float(input("Enter Database Mark: "))
    student["web"] = float(input("Enter Web Development Mark: "))

    return student


def calculate_results(student):

    # Calculate total marks
    total = (
        student["programming"] +
        student["database"] +
        student["web"]
    )

    # Calculate average mark
    average = total / 3

    # Determine final result
    if average >= 50:
        result = "Competent"
    else:
        result = "Not Yet Competent"

    student["total"] = total
    student["average"] = average
    student["result"] = result

    return student


def display_results(student):


    print("STUDENT RESULTS")
    print("------------------------")
    print(f"Student Number: {student['number']}")
    print(f"Student Name: {student['name']} {student['surname']}")
    print(f"Course: {student['course']}")
    print(f"Programming: {student['programming']}")
    print(f"Database: {student['database']}")
    print(f"Web Development: {student['web']}")
    print(f"Total: {student['total']}")
    print(f"Average: {student['average']:.2f}")
    print(f"Result: {student['result']}")


def save_results(student):


    file = open("student_results.txt", "w")

    # Write student information to the file
    file.write(f"Student Number: {student['number']}\n")
    file.write(f"Student Name: {student['name']} {student['surname']}\n")
    file.write(f"Course: {student['course']}\n")
    file.write(f"Programming: {student['programming']}\n")
    file.write(f"Database: {student['database']}\n")
    file.write(f"Web Development: {student['web']}\n")
    file.write(f"Total: {student['total']}\n")
    file.write(f"Average: {student['average']:.2f}\n")
    file.write(f"Result: {student['result']}\n")

    file.close()  # Close the file after writing

    print("Results saved successfully.")


def main():
    """
    Controls the execution of the program.

    Parameters:
        None

    Returns:
        None
    """

    # Login before continuing
    if login():

        # Capture student information
        student = capture_student()

        # Calculate results
        student = calculate_results(student)

        # Display results
        display_results(student)

        # Save results to a file
        save_results(student)


# Start the program
main()