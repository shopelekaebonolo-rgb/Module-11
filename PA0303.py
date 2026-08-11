from datetime import datetime

# Function to save student results to a file
def save_results():
    # Student information
    student_number = input("Enter Student Number: ")
    full_name = input("Enter Full Name: ")
    course = input("Enter Course: ")

    programming = float(input("Enter Programming Mark: "))
    database = float(input("Enter Database Mark: "))
    web_development = float(input("Enter Web Development Mark: "))

    # Calculations
    total = programming + database + web_development
    average = total / 3

    # Determine final result
    if average >= 50:
        result = "Competent"
    else:
        result = "Not Yet Competent"

    # Current date
    date_saved = datetime.now().strftime("%d %B %Y")

    # Save to file
    file = open("student_results.txt", "w")

    file.write(f"Student Number: {student_number}")
    file.write(f"Student Name: {full_name}")
    file.write(f"Course: {course}")
    file.write(f"Programming: {programming}")
    file.write(f"Database: {database}")
    file.write(f"Web Development: {web_development}")
    file.write(f"Total: {total}")
    file.write(f"Average: {average:.2f}")
    file.write(f"Result: {result}")
    file.write(f"Date Saved: {date_saved}")

    file.close()

    print("Student results saved successfully.")


# Function to read student results from the file
def read_results():
    file = open("student_results.txt", "r")

    print("STUDENT RESULTS")
    print("---------------------------")
    print(file.read())

    file.close()


# Call the functions
save_results()
read_results()