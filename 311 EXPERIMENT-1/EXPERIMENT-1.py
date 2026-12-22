import csv
import json
import requests

def calculate_total(marks):
    return sum(marks)

def calculate_grade(total):
    average=total/3

    if average>=90:
        return "A"
    elif average>=75:
        return "B"
    elif average>=50:
        return "C"
    else:
        return "F"


students=[]

with open("students.csv", "r") as file:
    reader=csv.DictReader(file)

    for row in reader:
        marks=[int(row["python"]), int(row["java"]), int(row["dbms"])]

        student={
            "name": row["name"],
            "total": calculate_total(marks),
            "grade": calculate_grade(calculate_total(marks))
        }

        students.append(student)



response = requests.get("https://jsonplaceholder.typicode.com/users")
data = response.json()


for i in range(len(students)):
    students[i]["extra_data"]=data[i]["email"]


with open("result.json", "w") as file:
    json.dump(students, file, indent=4)

print("Student records saved successfully!")
