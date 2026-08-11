
# Capture Student Information

try:
    student_number = input("Enter Student Number: ")
    student_name = input("Enter Student Name: ")

    # Handle invalid age
    age = int(input("Enter Age: "))

    # Handle invalid Programming mark
    programming = float(input("Enter Programming Mark: "))
    if programming < 0 or programming > 100:
        raise ValueError("Programming mark must be between 0 and 100.")

    # Handle invalid Database mark
    database = float(input("Enter Database Mark: "))
    if database < 0 or database > 100:
        raise ValueError("Database mark must be between 0 and 100.")

    # Handle invalid Web Development mark
    web = float(input("Enter Web Development Mark: "))
    if web < 0 or web > 100:
        raise ValueError("Web Development mark must be between 0 and 100.")

    # Handle division by zero
    number_of_subjects = 3

    average = (programming + database + web) / number_of_subjects

except ValueError as error:
    print("Invalid input:", error)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

else:
    print("Student Information Captured Successfully")
    print(f"Student Name: {student_name}")
    print(f"Age: {age}")
    print(f"Average: {average:.2f}")

finally:
    print("Student information process completed.")


# Read Results File

try:
    file = open("student_results.txt", "r")

    print("Student Results")
    print("----------------")
    print(file.read())

    file.close()

except FileNotFoundError:
    print("Error: student_results.txt was not found.")

finally:
    print("File operation completed.")