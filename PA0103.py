Programmingmark = 82
Databasemark = 76
Webdevelopmentmark = 88
total = Programmingmark + Databasemark + Webdevelopmentmark

def marks(Programmingmark, Databasemark, Webdevelopmentmark):
    return total

print(marks(82, 76, 88))

averagemark =  (Programmingmark + Databasemark + Webdevelopmentmark)/3
print(f'Average Mark is {averagemark}%')

highestmark = max(Programmingmark, Databasemark, Webdevelopmentmark)
print(f'Highest Mark is {highestmark}%')


lowestmark = min(Programmingmark, Databasemark, Webdevelopmentmark)
print(f'Lowest Mark is {lowestmark}%')

if averagemark >= 50:
    print(f'averagemark greater or equal to 50')
else:
    print(f'averagemark is not greater or equal to 50')

if Programmingmark >= 40 and Databasemark >= 40 and Webdevelopmentmark >= 40:
    print("The student passed all three subjects.")
else:
    print("The student failed one or more subjects.")

if Programmingmark >= 75 or Databasemark >= 75 or Webdevelopmentmark >= 75:
    print("The student achieved a distinction in at least one subject.")
else:
    print("The student did not achieve a distinction in any subject.")