


# Example 2 - company employees
company = {
    "emp1": {"name": "John",  "dept": "HR",      "salary": 50000},
    "emp2": {"name": "Sarah", "dept": "IT",      "salary": 75000},
    "emp3": {"name": "Mike",  "dept": "Finance", "salary": 60000}
}


for key, value in company.items():

    if value["dept"]=="IT":
        print(f"{value["name"]}")

# find highest salary

high=0
employee=""

for key , value in company.items():
    if value["salary"]>high:
        high=value["salary"]
        employee=value["name"]
print(f"Highest salaries emp is {employee} with salary {high}")

names  = ["Rahul", "Alice", "Bob"]
marks  = [85, 92, 78]

result = dict(zip(names, marks))
print(result)