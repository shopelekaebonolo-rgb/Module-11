<<<<<<< HEAD
def capture_student():
    # Get student information from the console
    Studentnumber = input("Enter Student Number: ")
    Studentname = input("Enter Student Name: ")
    Studentsurname = input("Enter Student Surname: ")
    Studentage = int(input("Enter Student Age: "))
    Coursename = input("Enter Course Name: ")

    # Get subject marks and convert them to numbers
    Programmingmark = float(input("Enter Programming Mark: "))
    Databasemark = float(input("Enter Database Mark: "))
    Webdevelopmentmark = float(input("Enter Web Development Mark: "))

    # Display the captured information
    print("STUDENT INFORMATION")
    print("-----------------------------")
    print(f"Student Number: {Studentnumber}")
    print(f"Student Name: {Studentname} {Studentsurname}")
    print(f"Age: {Studentage}")
    print(f"Course: {Coursename}")
    print(f"Programming Mark: {Programmingmark}")
    print(f"Database Mark: {Databasemark}")
    print(f"Web Development Mark: {Webdevelopmentmark}")


# Call the function
=======
def capture_student():
    # Get student information from the console
    Studentnumber = input("Enter Student Number: ")
    Studentname = input("Enter Student Name: ")
    Studentsurname = input("Enter Student Surname: ")
    Studentage = int(input("Enter Student Age: "))
    Coursename = input("Enter Course Name: ")

    # Get subject marks and convert them to numbers
    Programmingmark = float(input("Enter Programming Mark: "))
    Databasemark = float(input("Enter Database Mark: "))
    Webdevelopmentmark = float(input("Enter Web Development Mark: "))

    # Display the captured information
    print("STUDENT INFORMATION")
    print("-----------------------------")
    print(f"Student Number: {Studentnumber}")
    print(f"Student Name: {Studentname} {Studentsurname}")
    print(f"Age: {Studentage}")
    print(f"Course: {Coursename}")
    print(f"Programming Mark: {Programmingmark}")
    print(f"Database Mark: {Databasemark}")
    print(f"Web Development Mark: {Webdevelopmentmark}")


# Call the function
>>>>>>> 8528a126f6ffd4ff006606fd3fe249b87bd8aaba
capture_student()