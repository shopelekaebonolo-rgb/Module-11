marks = [65, 72, 80]
total = 0
for mark in marks:
    total += mark
average = total / len(marks)
if average >= 50:
    print("Pass")
else:
    print("Fail")

# 1. Create a list to store the student's marks.
# 2. Use a for loop to go through each mark in the list.
# 3. Add each mark to the total.
# 4. Calculate the average by dividing the total
#    by the number of marks in the list.
# 5. Check if the average is 50 or higher.
#    If it is, display "Pass"; otherwise, display "Fail".
# 6. Expected output:
# The marks are 65, 72, and 80.
# Total = 65 + 72 + 80 = 217
# Average = 217 / 3 = 72.33
# Since 72.33 is greater than or equal to 50,
# the program will display:
# Pass