
# Q1. Print numbers from 1 to 10 using a for loop.

# Q2. Take a list of numbers [2, 5, 8, 11, 14].
#     Print only numbers greater than 7.

# Q3. Take a list of names ["Rahul", "Alice", "Bob", "Charlie"].
#     Print each name with its position number starting from 1.
#     Example:
#     1. Rahul
#     2. Alice
#     3. Bob
#     4. Charlie

# Q1. Print all numbers from 1 to 20 using a for loop.

# Q2. Print all even numbers from 1 to 20 using a for loop.

# Q3. Take a list ["cat", "dog", "fish", "bird"].
#     Print each animal on a separate line.

# Q4. Print the multiplication table of 5 (from 1 to 10).
#     Example:
#     5 x 1 = 5
#     5 x 2 = 10

# Q5. Take a list of numbers [10, 20, 30, 40, 50].
#     Print each number and its double.
#     Example:
#     10 -> 20
#     20 -> 40

# Example 2 - loop through numbers and print double

# Example 3 - loop through numbers and find sum


# Example 7 - loop and find largest number  


# Q7. Take a list of names and marks (two separate lists).
#     Print the name of the student with the highest mark

# - conver all names to uppercase 

# --- Tuple Unpacking ---
# Assign tuple values directly to variables


# Q15. Take a tuple of (name, age) pairs.
#      Example: (("Rahul", 25), ("Alice", 17), ("Bob", 30), ("Charlie", 15))
#      Print only names of people who are 18 or above.



# Q21. Take a tuple of numbers (1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
#      Print the numbers in reverse order without using slicing.

# Q24. Take a tuple of (name, age, city) for 3 students.
#      Print only students who are from "Hyderabad".

# Q25. Take a tuple of numbers (1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
#      Split into two tuples — one for even, one for odd numbers.
#      (use loop and convert back to tuple)

# Example 9 - merge two dictionaries
dict1 = {"name": "Rahul", "age": 25}
dict2 = {"city": "Hyderabad", "email": "rahul@gmail.com"}

single_dict={}
for key, value in dict1.items():
    single_dict[key]=value
for key,value in dict2.items():
    single_dict[key]=value
print(single_dict)


