
# Q3. Write a function larger(a, b) that returns the larger of two numbers.

#  Write a function power(number, exp=2) that returns number raised to exp.

# Q5. Write a function student_info(name, age, city) that returns a dictionary with those three keys. Call it and print each value.

# Q6. Write a function get_stats(marks) that takes a list of marks and returns total, average, highest, lowest as multiple values.


# marks = [78, 92, 45, 88, 63]


# Q7. Write a function is_even(number) that returns True if even, False if odd.


# Q1. Write a function count_vowels(word) that returns the number of vowels in a word.



# Q2. Write a function calculator(a, b, operator) that performs +, -, *, / based on the operator passed.


# calculator(10, 5, "+")  → 15
# calculator(10, 5, "/")  → 2.0

# args 

# Q3. Write a function count_args(*args) that prints how many arguments were passed
# Q1. Write a function show_student(**kwargs) that prints each key and value.


with open("notes.txt", "w") as file:
    file.write("Line 1: Hello!\n")
    file.write("Line 2: Learning file handling.\n")
    file.write("Line 3: Python is great!\n")

print('file created')

with open("notes.txt", "r") as file:
    content = file.read()
    print(content)

