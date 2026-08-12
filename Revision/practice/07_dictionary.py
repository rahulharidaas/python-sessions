

# Q1. Create a dictionary for a student with keys: name, age, grade, city.
#     Print each key and value using a for loop.



# Q2. Create a dictionary of 5 countries and their capitals.
#     Ask the user to enter a country name and print its capital.
#     If not found, print "Country not found".
countries = {
    "India": "New Delhi",
    "USA": "Washington D.C.",
    "UK": "London",
    "France": "Paris",
    "Japan": "Tokyo"
}

country=input("Enter the country : ")
capital=countries.get(country)

if capital:
    print(f"capital of {country} is {capital}")
else:
    print("Country not found")



# Q3. Create a dictionary of items and prices.
#     Example: {"apple": 50, "banana": 20, "mango": 80}
#     Print the most expensive item.

inventory={"apple": 50, "banana": 20, "mango": 80}
high=""
expensive=None
for fruit, price in inventory.items():
    if expensive is None or price > expensive:
        expensive=price
        high=fruit
print(f"expensive item is {high} and price is {expensive}")




# Q4. Take a sentence from the user.
#     Count how many times each word appears.
#     Store in a dictionary and print it.
#     Example: "hi hello hi" -> {"hi": 2, "hello": 1}

# Q5. Create a dictionary of student names and marks.
#     Print names of students who scored above 75.

students = {
    "Rahul": 85,
    "Alice": 92,
    "Bob": 45,
    "Charlie": 78,
    "David": 60,
    "Eve": 88,
    "Frank": 33
}


for key , value in students.items():
    if value > 75:
        print(key )

# Q6. Create a dictionary of items and quantities.
#     Add 3 new items, update 2 existing items, remove 1 item.
#     Print the final dictionary.
inventory = {
    "apple": 50,
    "banana": 30,
    "mango": 20,
    "grapes": 15,
    "kiwi": 10
}


inventory["jack"]=101
inventory["orange"]=110
inventory["apple"]=10
inventory.pop("kiwi")

print(inventory)
# Q7. Take two lists — one of names, one of marks.
#     Create a dictionary using zip().
#     Print the student with the highest mark.

names = ["Rahul", "Alice", "Bob", "Charlie", "Eve"]
marks = [85, 92, 45, 78, 88]

student=dict(zip(names, marks))
print(student)


top_student=""
high_mark=None

for name , mark in student.items():
    if high_mark is None or mark > high_mark:
        high_mark=mark
        top_student=name
print(f"Top student is {name} and scored {high_mark}")
# Q8. Create a dictionary of monthly expenses.
#     Example: {"rent": 5000, "food": 3000, "travel": 1500}
#     Print total expenses and the most expensive category.

expenses = {
    "rent": 5000,
    "food": 3000,
    "travel": 1500,
    "entertainment": 2000,
    "utilities": 1200
}


total=0
expensive=""
exp_rate=None 

for name , rate in expenses.items():
    if exp_rate is None or rate > exp_rate:
        exp_rate=rate
        expensive=name
    total+=rate
print(f"Most expensive item is {expensive} -{exp_rate} and total is {total}")


# Q9. Take a list of words from the user (until they type 'done').
#     Count occurrences of each word using a dictionary.
#     Print the word that appears the most.

count={}

while True:
    word=input("Enter a word ('done to stop)")
    if word=="done":
        break
    count[word]=count.get(word,0)+1

for word, num in count.items():
    if highest is None or num > highest:
        highest = num
        top_word = word

print(f"Most frequent word: {top_word} ({highest} times)")

# Q10. Create a dictionary of 5 students and their marks.
#      Print: how many passed (>=50), how many failed,
#      average mark, and highest scorer.

students = {
    "Rahul": 85,
    "Alice": 45,
    "Bob": 78,
    "Charlie": 33,
    "Eve": 92
}

passed = 0
failed = 0
total = 0
top_scorer = ""
top_score = None

for name, mark in students.items():
    if mark >= 50:
        passed += 1
    else:
        failed += 1
    total += mark
    if top_score is None or mark > top_score:
        top_score = mark     
        top_scorer = name

avg = total / len(students)    

print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Average: {avg}")
print(f"Top scorer: {top_scorer} with {top_score}")


# Q1. Create a nested dictionary for 3 students.
#     Each student should have: name, age, marks.
#     Print each student's name and marks using a loop.

# Q2. Create a nested dictionary for 3 employees.
#     Each employee should have: name, department, salary.
#     Print only employees from the "IT" department.

# Q3. Create a nested dictionary for 3 products.
#     Each product should have: name, category, price.
#     Find and print the most expensive product.

# Q4. Create a nested dictionary for 3 students with marks.
#     Add a new student to the dictionary.
#     Update the marks of an existing student.
#     Print the final dictionary.

# Q5. Create a nested dictionary for 3 employees.
#     Print the average salary of all employees.
#     Print the name of the highest paid employee.

