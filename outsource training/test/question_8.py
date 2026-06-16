import json

students = [
    {"name": "Rahul", "age": 20, "city": "Pune", "marks": 85},
    {"name": "Priya", "age": 21, "city": "Mumbai", "marks": 92},
    {"name": "Amit", "age": 22, "city": "Nagpur", "marks": 70}
]

try:
    with open("students.json", "w") as f:
        json.dump(students, f, indent=4)

    with open("students.json", "r") as f:
        data = json.load(f)

        print("Students with marks > 75")

        for student in data:
            if student["marks"] > 75:
                print(student)

except FileNotFoundError:
    print("File not found")