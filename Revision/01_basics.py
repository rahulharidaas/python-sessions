# =============================
# REVISION - Variables & Data Types
# =============================

# --- What is a Variable? ---
# A variable is a container that stores a value.
# You give it a name, and assign a value using =

name = "Rahul"       # storing a text value
age = 25             # storing a number
height = 5.9         # storing a decimal number
is_student = True    # storing True or False

print(name, age, height, is_student)


# --- type() function ---
# type() tells you what kind of data is stored in a variable
print(type(name))        # <class 'str'>   - text
print(type(age))         # <class 'int'>   - whole number
print(type(height))      # <class 'float'> - decimal number
print(type(is_student))  # <class 'bool'>  - True or False


# --- Multiple Assignment ---
# You can assign the same value to multiple variables at once
x = y = z = 10
print(x, y, z)   # 10 10 10

# Or assign different values in one line
a, b, c = 1, 2, 3
print(a, b, c)   # 1 2 3


# --- Data Types in Python ---
# Python has 5 basic data types:

num = 100          # int   -> whole numbers like 1, 50, -10
pi = 3.14          # float -> decimal numbers like 3.14, -0.5
text = "Hello"     # str   -> text, always inside quotes
flag = False       # bool  -> only two values: True or False
nothing = None     # None  -> means "no value" or "empty"

print(type(num))     # <class 'int'>
print(type(pi))      # <class 'float'>
print(type(text))    # <class 'str'>
print(type(flag))    # <class 'bool'>
print(type(nothing)) # <class 'NoneType'>


# --- Type Conversion ---
# Sometimes you need to convert one type to another.
# Python gives you built-in functions for this.

print(int("42"))      # "42" is a string -> converted to number 42
print(float(10))      # 10 is int -> converted to 10.0
print(str(99))        # 99 is int -> converted to "99" (text)
print(bool(0))        # 0 always means False in Python
print(bool(1))        # any non-zero number means True
print(bool("hello"))  # non-empty string is also True
print(bool(""))       # empty string is False


# =============================
# REVISION - Operators
# =============================

# --- Arithmetic Operators ---
# Used to perform basic math operations

a = 10
b = 3

print(a + b)   # 13  -> Addition
print(a - b)   # 7   -> Subtraction
print(a * b)   # 30  -> Multiplication
print(a / b)   # 3.33 -> Division (always gives float)
print(a // b)  # 3   -> Floor Division (removes decimal part)
print(a % b)   # 1   -> Modulus (remainder after division)
print(a ** b)  # 1000 -> Exponent (10 to the power of 3)


# --- Comparison Operators ---
# Used to compare two values. Always returns True or False.

x = 10
y = 20

print(x == y)   # False -> are they equal?
print(x != y)   # True  -> are they NOT equal?
print(x > y)    # False -> is x greater than y?
print(x < y)    # True  -> is x less than y?
print(x >= y)   # False -> is x greater than or equal to y?
print(x <= y)   # True  -> is x less than or equal to y?


# --- Assignment Operators ---
# Used to assign or update a variable's value

n = 10
n += 5    # same as n = n + 5  -> n is now 15
n -= 3    # same as n = n - 3  -> n is now 12
n *= 2    # same as n = n * 2  -> n is now 24
n /= 4    # same as n = n / 4  -> n is now 6.0
n //= 2   # same as n = n // 2 -> n is now 3.0
n **= 3   # same as n = n ** 3 -> n is now 27.0
print(n)


# --- Logical Operators ---
# Used to combine multiple conditions

p = True
q = False

print(p and q)   # False -> both must be True
print(p or q)    # True  -> at least one must be True
print(not p)     # False -> reverses the value


# --- Real example using logical operators ---
age = 20
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Entry denied")


# =============================
# PRACTICE - Operators
# =============================

# Q1. Take two numbers a = 15, b = 4
#     Print: sum, difference, product, division, floor division, remainder, power

# Q2. Take marks = 75
#     Using assignment operators: add 10, then subtract 5, then multiply by 2
#     Print the final result

# Q3. Take age = 17
#     Check if age is between 18 and 60 (inclusive) using comparison + logical operators
#     Print "Valid working age" or "Not valid"

# Q4. Take two variables: is_raining = True, has_umbrella = False
#     Print "Go outside" only if it is NOT raining OR you have an umbrella

# Q5. Without running the code, guess the output:
#     print(10 % 3)1
#     print(10 // 3)3
#     print(2 ** 8)
#     print(10 / 2 == 5)

# Write your answers below:


