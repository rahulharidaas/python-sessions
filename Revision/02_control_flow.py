# =============================
# REVISION - Control Flow
# =============================

# --- if / elif / else ---
# Used to make decisions in your code.
# Python checks conditions top to bottom and runs the first one that is True.

marks = 75

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")       # this will run because 75 >= 75 is True
elif marks >= 60:
    print("Grade: C")
else:
    print("Grade: F")       # runs only if all above conditions are False


# --- Nested if ---
# An if inside another if

age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Access granted")
    else:
        print("No ID, access denied")
else:
    print("Too young")


# --- for loop ---
# Used to repeat something a fixed number of times, or go through a sequence.

# Loop through a range of numbers
for i in range(5):         # 0, 1, 2, 3, 4
    print(i)

# range(start, stop, step)
for i in range(1, 10, 2):  # 1, 3, 5, 7, 9
    print(i)

# Loop through a list
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print(fruit)


# --- while loop ---
# Repeats as long as a condition is True.
# Use when you don't know how many times to repeat.

count = 1
while count <= 5:
    print(count)
    count += 1    # very important! without this the loop runs forever


# --- break and continue ---
# break    -> stops the loop completely
# continue -> skips the current iteration and moves to the next

for i in range(10):
    if i == 5:
        break         # stops when i reaches 5
    print(i)          # prints 0 1 2 3 4

for i in range(10):
    if i % 2 == 0:
        continue      # skips even numbers
    print(i)          # prints 1 3 5 7 9


# =============================
# PRACTICE - Control Flow
# =============================

# Q1. Ask user to enter a number. Print if it is positive, negative, or zero.

# Q2. Ask user for a number. Print all numbers from 1 to that number using a for loop.

# Q3. Print multiplication table of any number entered by the user (1 to 10).

# Q4. Use a while loop to keep asking the user to guess a secret number (say 7).
#     Stop the loop when they guess correctly and print "You got it!".

# Q5. Loop through numbers 1 to 20.
#     Print "Fizz" if divisible by 3, "Buzz" if divisible by 5,
#     "FizzBuzz" if divisible by both, else print the number.

# Write your answers below:
