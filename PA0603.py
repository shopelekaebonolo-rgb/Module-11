from os import remove
import os
import datetime
import math

TARGET_FOLDER = "student_records"
myfile = open(" student_results.txt ", 'w')

def show_current_directory():
    cwd = os.getcwd()
    print(f"Current working directory: {cwd}")


def create_folder_if_missing(student_records):
   
    if not os.path.exists(student_records):
        os.mkdir(student_records)
        print(f"Folder '{student_records}' created.")
    else:
        print(f"Folder '{student_records}' already exists.")



today = datetime.date.today()
print(today.strftime("%d %B %Y"))

averageup = math.ceil(34.12456)
print(averageup)

averagedown = math.floor(67.89476)
print(averagedown)

calculatesqrt = math.sqrt(144)
print(calculatesqrt)