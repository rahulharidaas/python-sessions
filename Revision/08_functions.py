# =============================
# REVISION - Functions
# =============================

# --- What is a Function? ---
# A function is a block of code that does ONE specific job.
# You define it once and call it as many times as you want.
# Avoids repeating the same code again and again.

# --- Parts of a Function ---
#
# def greet(name):
# ^^^  ^^^^^  ^^^^
#  |     |      |
#  |     |      └── parameter — input the function needs
#  |     └── function name — you choose this
#  └── keyword — tells Python "I'm creating a function"
#
#     print(f"Hello, {name}!")
#     ^^^^^^^^^^^^^^^^^^^^^^^^
#            body — the actual code that runs
#
# greet("Rahul")
# ^^^^^  ^^^^^
#   |      |
#   |      └── argument — actual value you pass
#   └── calling the function
#
# Parameter vs Argument:
# name     in def greet(name)   → parameter (placeholder)
# "Rahul"  in greet("Rahul")   → argument  (actual value)

# Without function — repeated code:
# print("Hello, Rahul!")
# print("Hello, Alice!")
# print("Hello, Bob!")

# With function — write once, use many times:
def greet(name):
    print(f"Hello, {name}!")

greet("Rahul")   # Hello, Rahul!
greet("Alice")   # Hello, Alice!
greet("Bob")     # Hello, Bob!


# --- Defining a Function ---
# def  → keyword to define a function
# name → what you call the function
# ()   → parameters go inside brackets
# :    → colon to start the block

def say_hello():       # no parameters
    print("Hello!")

say_hello()            # calling the function


# --- Parameters & Arguments ---
# Parameter → variable in the function definition
# Argument  → actual value you pass when calling

def add(a, b):         # a and b are parameters
    print(a + b)

add(3, 5)              # 3 and 5 are arguments → prints 8
add(10, 20)            # prints 30


# --- Return Value ---
# return sends a value back to wherever the function was called
# Without return, function returns None

def multiply(a, b):
    return a * b       # sends result back

result = multiply(4, 5)
print(result)          # 20

# difference between print and return inside function:
def with_print(a, b):
    print(a + b)       # just displays, can't use the value later

def with_return(a, b):
    return a + b       # sends value back, can store and use it

x = with_return(3, 4)
print(x * 2)           # 14 — we can use the returned value!


# --- Default Parameters ---
# Give a parameter a default value — used if no argument is passed

def greet(name, message="Hello"):
    print(f"{message}, {name}!")

greet("Rahul")              # Hello, Rahul!   (uses default)
greet("Alice", "Welcome")   # Welcome, Alice! (overrides default)


# --- Multiple Return Values ---
# A function can return more than one value using a tuple

def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([3, 1, 4, 1, 5, 9])
print(low, high)    # 1 9


# --- *args — Variable Number of Arguments ---
# Use when you don't know how many arguments will be passed
# *args collects all arguments into a TUPLE

def total(*args):
    sum = 0
    for num in args:
        sum += num
    return sum

print(total(1, 2, 3))          # 6
print(total(10, 20, 30, 40))   # 100


# --- **kwargs — Keyword Arguments ---
# Use when you want to pass named arguments
# **kwargs collects them into a DICTIONARY

def show_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

show_info(name="Rahul", age=25, city="Hyderabad")
# name: Rahul
# age: 25
# city: Hyderabad


# --- *args and **kwargs together ---
def display(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)

display(1, 2, 3, name="Rahul", city="Hyderabad")
# args: (1, 2, 3)
# kwargs: {'name': 'Rahul', 'city': 'Hyderabad'}


# --- Variable Scope ---
# Variables inside a function are LOCAL — not accessible outside

def my_func():
    x = 10        # local variable
    print(x)

my_func()
# print(x)      # ERROR! x doesn't exist outside the function

# Global variable — accessible everywhere
y = 100

def show_y():
    print(y)      # can READ global variable

show_y()          # 100


# =============================
# PRACTICE - Functions
# =============================

# Q1. Write a function that takes a name and prints "Welcome, <name>!"

# Q2. Write a function that takes two numbers and returns the larger one.

# Q3. Write a function that takes a list of numbers and returns the sum,
#     min, max and average.

# Q4. Write a function with a default parameter:
#     power(number, exp=2) — returns number raised to exp.
#     power(3) → 9, power(2, 3) → 8

# Q5. Write a function using *args that takes any number of marks
#     and returns the average.

# Q6. Write a function using **kwargs that takes student info
#     (name, age, grade) and prints each detail.

# Write your answers below:
