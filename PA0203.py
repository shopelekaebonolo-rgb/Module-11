average = 66
if average <= 100 and average >=75:
    result = "Distinction"
elif average <= 74 and average>=60:
    result = "Competent"
elif average <=59 and average>=50:
    result = "Pass"
else:
    result = "Not Competent"

print(result)