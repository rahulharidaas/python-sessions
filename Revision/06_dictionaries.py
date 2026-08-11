# =============================
# REVISION - Dictionaries
# =============================

# --- What is a Dictionary? ---
# A dictionary stores data in KEY: VALUE pairs.
# Keys must be unique. Values can be anything.
# Dictionaries are mutable — you can change them after creation.
# Uses {} curly braces.

student = {
    "name": "Rahul",
    "age": 25,
    "city": "Hyderabad"
}

print(student)
print(type(student))   # <class 'dict'>


# --- Accessing Values ---
# Use the key inside [] or use .get()

print(student["name"])       # Rahul
print(student["age"])        # 25

# .get() is safer — returns None if key doesn't exist
print(student.get("city"))   # Hyderabad
print(student.get("phone"))  # None (no error!)
# print(student["phone"])    # ERROR! KeyError


# --- Adding & Updating ---
# Add a new key-value pair
student["email"] = "rahul@gmail.com"
print(student)

# Update an existing key
student["age"] = 26
print(student)


# --- Removing Items ---
student.pop("city")           # removes by key
print(student)

student2 = {"a": 1, "b": 2, "c": 3}
del student2["b"]             # another way to remove
print(student2)


# --- Useful Dictionary Methods ---
person = {
    "name": "Alice",
    "age": 22,
    "city": "Mumbai"
}

print(person.keys())    # dict_keys(['name', 'age', 'city'])
print(person.values())  # dict_values(['Alice', 22, 'Mumbai'])
print(person.items())   # dict_items([('name', 'Alice'), ...])

# check if key exists
print("name" in person)   # True
print("phone" in person)  # False


# --- Looping through a Dictionary ---
for key in person:
    print(key)                      # prints only keys

for key, value in person.items():
    print(f"{key} : {value}")       # prints key and value


# --- Nested Dictionary ---
# A dictionary inside a dictionary

students = {
    "student1": {"name": "Rahul", "age": 25, "marks": 85},
    "student2": {"name": "Alice", "age": 22, "marks": 92},
    "student3": {"name": "Bob",   "age": 23, "marks": 78}
}

print(students["student1"])              # {'name': 'Rahul', 'age': 25, 'marks': 85}
print(students["student1"]["name"])      # Rahul
print(students["student2"]["marks"])     # 92

# loop through nested dictionary
for key, value in students.items():
    print(f"{key} -> {value['name']} scored {value['marks']}")


# --- Dictionary from two lists using zip() ---
names  = ["Rahul", "Alice", "Bob"]
marks  = [85, 92, 78]

result = dict(zip(names, marks))
print(result)   # {'Rahul': 85, 'Alice': 92, 'Bob': 78}


# Key points:

# zip() pairs lists together item by item
# Stops at the shortest list if lengths differ
# dict(zip(keys, values)) is the quickest way to create a dictionary from two lists

# =============================
# PRACTICE - Dictionaries
# =============================

# Q1. Create a dictionary for a student with keys: name, age, grade, city.
#     Print each key and value using a for loop.

# Q2. Create a dictionary of 5 countries and their capitals.
#     Ask the user to enter a country name and print its capital.
#     If not found, print "Country not found".

# Q3. Create a dictionary of items and prices.
#     Example: {"apple": 50, "banana": 20, "mango": 80}
#     Print the most expensive item.

# Q4. Take a sentence from the user.
#     Count how many times each word appears.
#     Store in a dictionary and print it.
#     Example: "hi hello hi" -> {"hi": 2, "hello": 1}

# Q5. Create a dictionary of student names and marks.
#     Print names of students who scored above 75.

# Write your answers below:


# Example 8 - count occurrences using dictionary
words = ["apple", "banana", "apple", "mango", "banana", "apple"]

count={}

for word in words:
    if word in count:
        count[word]+=1
    else:
        count[word]=1
print(count)

# Example 9 - merge two dictionaries
dict1 = {"name": "Rahul", "age": 25}
dict2 = {"city": "Hyderabad", "email": "rahul@gmail.com"}

single_dict={}
for key, value in dict1.items():
    single_dict[key]=value
for key,value in dict2.items():
    single_dict[key]=value
print(single_dict)

