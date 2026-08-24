# =============================
# REVISION - Error Handling
# =============================

# --- What is Error Handling? ---
# When something goes wrong in your program, Python raises an ERROR.
# Without error handling → program CRASHES.
# With error handling → program handles the error and CONTINUES.

# Example — program crashes without error handling:
# number = int(input("Enter a number: "))
# print(10 / number)
# If user enters 0 → ZeroDivisionError → CRASH!


# --- try / except ---
# try   → code that might cause an error
# except → what to do if error happens

try:
    number = int(input("Enter a number: "))
    print(10 / number)
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Please enter a valid number!")


# --- Common Error Types ---
# ZeroDivisionError → dividing by zero
# ValueError        → wrong type of value (e.g. int("hello"))
# TypeError         → wrong type (e.g. "hello" + 5)
# FileNotFoundError → file doesn't exist
# IndexError        → list index out of range
# KeyError          → dictionary key doesn't exist
# NameError         → variable not defined


# --- Catching Multiple Errors ---
try:
    numbers = [1, 2, 3]
    print(numbers[10])        # IndexError
except IndexError:
    print("Index out of range!")
except Exception as e:        # catches ANY other error
    print(f"Something went wrong: {e}")


# --- else clause ---
# else block runs only if NO error occurred

try:
    number = int(input("Enter a number: "))
    result = 10 / number
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Invalid input!")
else:
    print(f"Result: {result}")    # runs only if no error


# --- finally clause ---
# finally block ALWAYS runs — with or without error
# Used for cleanup (closing files, database connections)

try:
    number = int(input("Enter a number: "))
    result = 10 / number
except ZeroDivisionError:
    print("Cannot divide by zero!")
finally:
    print("This always runs!")    # runs no matter what


# --- Raising Custom Errors ---
# You can raise your own errors using raise

def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    if age > 150:
        raise ValueError("Age is too high!")
    return f"Valid age: {age}"

try:
    print(check_age(-5))
except ValueError as e:
    print(f"Error: {e}")


# --- Exception as e ---
# Stores the error message in variable e

try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")    # Error: division by zero


# --- try/except with File Handling ---
try:
    with open("missing.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found!")


# --- Summary ---
# try     → code that might fail
# except  → handle the error
# else    → runs if NO error
# finally → ALWAYS runs
# raise   → create your own error


# =============================
# PRACTICE - Error Handling
# =============================

# Q1. Ask the user to enter two numbers and divide them.
#     Handle ZeroDivisionError and ValueError.

# Q2. Ask the user to enter a number.
#     Keep asking until they enter a valid number (handle ValueError).

# Q3. Write a function that takes a list and an index.
#     Return the item at that index.
#     Handle IndexError if index is out of range.

# Q4. Write a function check_age(age) that raises a ValueError
#     if age is negative or above 150.

# Q5. Try to open a file that doesn't exist.
#     Handle FileNotFoundError and create the file if it doesn't exist.

# Write your answers below:
