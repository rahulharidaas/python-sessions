
import json

student = {
    "name": "Rahul",
    "age": 25,
    "marks": [78, 92, 85],
    "city": "Hyderabad"
}

with open("student.json","w") as file:

    json.dump(student, file, indent=1)


print("json created")


with open("student.json", "r") as file:
    data=json.load(file)


for key, value in data.items():
    print(f"{key} : {value}")

