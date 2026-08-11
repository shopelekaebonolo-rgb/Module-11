# Get input
programming_mark = float(input("Enter Programming Mark: "))
database_mark = float(input("Enter Database Mark: "))
web_mark = float(input("Enter Web Development Mark: "))

# Calculate the average
average = (programming_mark + database_mark + web_mark) / 3

# Display the results
print("Student Results")
print("----------------")
print(f"Programming: {programming_mark}")
print(f"Database: {database_mark}")
print(f"Web Development: {web_mark}")
print(f"Average Mark: {average:.2f}")