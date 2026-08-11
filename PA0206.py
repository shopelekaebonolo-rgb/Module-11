choice = 0

while choice != 5:
    print("STUDENT RESULTS MANAGEMENT SYSTEM")
    print("1. Capture student information")
    print("2. Display student results")
    print("3. Save results to file")
    print("4. Read results from file")
    print("5. Exit")

    choice = int(input("Enter your choice (1-5): "))

    if choice == 1:
        print("Capture student information selected.")

    elif choice == 2:
        print("Display student results selected.")

    elif choice == 3:
        print("Save results to file selected.")

    elif choice == 4:
        print("Read results from file selected.")

    elif choice == 5:
        print("Exiting the system... Goodbye!")

    else:
        print("Error: Invalid option. Please enter a number between 1 and 5.")