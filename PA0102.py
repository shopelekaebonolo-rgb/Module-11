name = "Bonolo"
surname = "Shopelekae"
Studentnumber = 101
studentage = 19
Coursename = "SoftwareDevelopment"
Databasemark = '76%'
Webdevelopmentmark = '88%'
fulltimestudentstatuse = "Yes"

print(name.upper() + " " + surname)
print(len(name) + len(surname))

Registrationfee = 3500.00
result = round(Registrationfee, 2)
print(result)

Programmingmark = str('82')
Programmingmark_float = float(Programmingmark)
print(Programmingmark_float)

print(f'Hello, my name is {name} and I am {studentage} years old and my student is {Studentnumber}. My course name is {Coursename} and my web development mark is {Webdevelopmentmark}, database mark is {Databasemark} and programming mark is {Programmingmark} and  {fulltimestudentstatuse} Im a full-time student. I paid {Registrationfee} for registration fee')