Programming= 78
Database = 65
WebDevelopment = 72

Total = Programming + Database + WebDevelopment
print(f"Total Mark: {Total}")


subjects = {
    "Programming": 78,
    "Database": 65,
    "Web Development": 72
}

count = 0

for subject, mark in subjects.items():
    count += 1

print(f"Number of Subjects: {count}")

average = Total/count
print(f"Average Mark:{average}")