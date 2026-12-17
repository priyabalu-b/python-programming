#key value
student = {
    "name": "Priya",
    "age": 20,
    "mark": 90
}
for key, value in student.items():
    print(key, ":", value)

print(student["name"])
print(student["age"])
print(student["mark"])
print(student.get("name"))
print(student.get("city", "Not available"))

student = {
    "name": "Priya",
    "mark": 90,
    "department": "CSE"
}
print(student)
student["mark"] = 95
print("Updated:", student)

#merge dicts

a = {"name": "Priya", "age": 20}
b = {"city": "Namakkal", "mark": 90}
a.update(b)
print(a)

#nested dict
students = {
    "student1": {
        "name": "Priya",
        "mark": 90
    },
    "student2": {
        "name": "Ramya",
        "mark": 85
    }
}

print(students["student1"]["name"])
print(students["student2"]["mark"])