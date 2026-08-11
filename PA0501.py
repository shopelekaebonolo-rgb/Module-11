student_name = input("Enter student name: ")

# Convert the input to an integer
mark = int(input("Enter student mark: "))

if mark >= 50:
    print(student_name, "has passed")
else:
    print(student_name, "has failed")