import random


def creatingStudentiD():
    studentref= ""
    for i in range(1,4):
       num = str(random.randint(1,10))
       
       studentref = studentref+num
    return studentref

ID = creatingStudentiD()

print(f'student Reference :ST{ID}')


def creatingVerificationcode():
    verificode = ""
    for i in range(1,4):
        number = str(random.randint(1,10))

        verificode = verificode+number
    return verificode

code = creatingVerificationcode()

print(f'Verification Code: {code}')



