student = {"name": "Ali", "age": 20, "grade": "A"}

print(student["name"])
print(student["age"])

student["grade"] = "A+"

for key, value in student.items():
    print(key, ":", value)