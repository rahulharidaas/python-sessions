# =============================
# REVISION - Tuples
# =============================

# --- What is a Tuple? ---
# A tuple is an ordered collection of items just like a list.
# The KEY difference — tuples are IMMUTABLE (cannot be changed after creation).
# Tuples use () instead of []

fruits = ("apple", "banana", "mango")
numbers = (1, 2, 3, 4, 5)
mixed = (1, "hello", 3.14, True)

print(fruits)
print(type(fruits))   # <class 'tuple'>


# --- Indexing & Slicing ---
# Same as lists — index starts at 0

print(fruits[0])      # apple
print(fruits[-1])     # mango
print(numbers[1:4])   # (2, 3, 4)
print(numbers[::-1])  # (5, 4, 3, 2, 1)


# --- Tuples are Immutable ---
# You CANNOT change, add, or remove items from a tuple

# fruits[0] = "grapes"   # ERROR! TypeError: 'tuple' object does not support item assignment
# fruits.append("grapes") # ERROR! tuples have no append method


# --- Tuple with One Item ---
# You MUST add a comma, otherwise Python treats it as just a value in brackets

single = ("hello",)   # this is a tuple
not_tuple = ("hello") # this is just a string!

print(type(single))    # <class 'tuple'>
print(type(not_tuple)) # <class 'str'>


# --- Tuple Unpacking ---
# Assign tuple values directly to variables

person = ("Rahul", 25, "Hyderabad")
name, age, city = person

print(name)   # Rahul
print(age)    # 25
print(city)   # Hyderabad

# swap two variables using tuple unpacking
a = 10
b = 20
a, b = b, a
print(a, b)   # 20 10


# --- Useful Tuple Methods ---
# Tuples only have 2 methods (unlike lists) because they are immutable

nums = (1, 2, 2, 3, 3, 3, 4)

print(nums.count(3))   # 3 -> how many times 3 appears
print(nums.index(2))   # 1 -> index of first occurrence of 2


# --- Tuple vs List ---
# Use a tuple when data should NOT change — like coordinates, RGB colors, days of week
# Use a list when data needs to change — like a shopping cart, student names

coordinates = (19.07, 72.87)   # latitude, longitude — shouldn't change
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


# --- Converting between Tuple and List ---
my_tuple = (1, 2, 3)
my_list = list(my_tuple)   # tuple -> list
my_list.append(4)
my_tuple = tuple(my_list)  # list -> tuple
print(my_tuple)             # (1, 2, 3, 4)


# --- Looping through a Tuple ---
for fruit in fruits:
    print(fruit)

for index, fruit in enumerate(fruits):
    print(f"{index} -> {fruit}")


# =============================
# PRACTICE - Tuples
# =============================

# Q1. Create a tuple of 5 cities. Print the first, last, and middle city.

# Q2. Try to change an item in a tuple. What error do you get? Write it in a comment.

# Q3. Create a tuple of (name, age, city) and unpack it into 3 variables. Print each.

# Q4. Take a tuple of numbers (3, 1, 4, 1, 5, 9, 2, 6).
#     Convert to a list, sort it, remove duplicates, then convert back to tuple.

# Q5. Create a tuple of marks. Find the highest, lowest, and average mark.

# Write your answers below:
