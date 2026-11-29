"""import csv
students = []
with open("me.csv") as file:
  
   reader = csv.DictReader(file)
   for row in reader:
       student = {"name": row["name"], "house": row["home"]}
       students.append(student)


for student in sorted(students, key=lambda student:student["name"], reverse=True):# lambda is an anonymous function that takes a student and returns the name of the student. The sorted function sorts the students by name in reverse order.
     print(f"{student['name']} is in {student['house']}")
"""

import csv
name = input("Name: ")
home = input("Home: ")
with open ("me.csv","a") as file:
    writer=csv.DictWriter(file, fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})