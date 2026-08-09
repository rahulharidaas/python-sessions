# =============================
# REVISION - Lists
# =============================

# --- What is a List? ---
# A list is an ordered collection of items.
# It can hold any data type and allows duplicates.
# Lists are mutable — you can change them after creation.

fruits = ["apple", "banana", "mango"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]   # different types in one list

print(fruits)
print(numbers)
print(mixed)


# --- Indexing & Slicing ---
# Same as strings — index starts at 0, negative counts from end

print(fruits[0])     # apple
print(fruits[-1])    # mango
print(numbers[1:4])  # [2, 3, 4]
print(numbers[::-1]) # [5, 4, 3, 2, 1] -> reversed list


# --- Adding Items ---
fruits.append("orange")       # adds to the END
fruits.insert(1, "grapes")    # inserts at index 1
print(fruits)

nums = [1, 2, 3]
nums.extend([4, 5, 6])        # adds multiple items to the end
print(nums)


# --- Removing Items ---
fruits.remove("banana")       # removes by VALUE (first occurrence)
fruits.pop()                  # removes last item
fruits.pop(0)                 # removes item at index 0
print(fruits)


# --- Modifying Items ---
# Lists are mutable — you can change any item directly

numbers = [1, 2, 3, 4, 5]
numbers[0] = 100              # change first item
print(numbers)                # [100, 2, 3, 4, 5]


# --- Useful List Functions ---
nums = [3, 1, 4, 1, 5, 9, 2, 6]

print(len(nums))        # 8      -> number of items
print(min(nums))        # 1      -> smallest value
print(max(nums))        # 9      -> largest value
print(sum(nums))        # 31     -> sum of all items
print(nums.count(1))    # 2      -> how many times 1 appears
print(nums.index(5))    # 4      -> index of value 5


# --- Sorting ---
nums.sort()             # sorts in place (modifies original)
print(nums)             # [1, 1, 2, 3, 4, 5, 6, 9]

nums.sort(reverse=True) # sorts in descending order
print(nums)

nums2 = [3, 1, 4]
print(sorted(nums2))    # returns a NEW sorted list, original unchanged
print(nums2)            # still [3, 1, 4]


# --- Looping through a List ---
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)

# loop with index using enumerate()
for index, fruit in enumerate(fruits):
    print(f"{index} -> {fruit}")


# --- List Comprehension ---
# A short way to create a new list based on an existing one

numbers = [1, 2, 3, 4, 5]

squares = [n ** 2 for n in numbers]          # square each number
print(squares)                                # [1, 4, 9, 16, 25]

evens = [n for n in numbers if n % 2 == 0]  # only even numbers
print(evens)                                  # [2, 4]


#[  what to do   for item in list   if condition  ]
#      ↑               ↑                  ↑
#  expression       loop            optional filter



# --- Nested Lists ---
# A list inside a list — like a table/grid

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])      # [1, 2, 3] -> first row
print(matrix[1][2])   # 6 -> row 1, column 2


# =============================
# PRACTICE - Lists
# =============================

# Q1. Create a list of 5 numbers. Print the sum, min, max, and average.

# Q2. Ask user to enter 5 names one by one, store them in a list.
#     Then print the list in sorted order.

# Q3. Create a list of numbers 1-10 using range().
#     Use list comprehension to create a new list with only odd numbers.

# Q4. Take a list of numbers. Remove all duplicates and print the result.
#     Example: [1, 2, 2, 3, 3, 3, 4] -> [1, 2, 3, 4]

# Q5. Take a list of names. Print only names that start with the letter 'A'.

# Write your answers below:


# =============================
# MEDIUM & HARD PRACTICE - Lists
# =============================

# Q6. Take a list of numbers. Print the second largest number.
#     Example: [3, 1, 4, 1, 5, 9, 2, 6] -> 6

# Q7. Take two lists and merge them into one without duplicates.
#     Example: [1, 2, 3] and [2, 3, 4, 5] -> [1, 2, 3, 4, 5]

# Q8. Take a list of numbers. Separate them into two lists —
#     one for even numbers and one for odd numbers.
#     Use list comprehension for both.

# Q9. Take a list of words. Return a new list with the LENGTH of each word.
#     Example: ["apple", "hi", "banana"] -> [5, 2, 6]

# Q10. Take a list of numbers. Rotate the list by k positions to the right.
#      Example: [1, 2, 3, 4, 5], k=2 -> [4, 5, 1, 2, 3]

# Q11. Take a list of sentences. Count how many sentences contain the word "Python".
#      Example: ["I love Python", "Java is okay", "Python is great"] -> 2

# Q12. Flatten a nested list into a single list.
#      Example: [[1, 2], [3, 4], [5, 6]] -> [1, 2, 3, 4, 5, 6]
#      Use list comprehension.

# Q13. Take a list of numbers. Find all pairs that add up to a target sum.
#      Example: [1, 2, 3, 4, 5], target=5 -> [(1,4), (2,3)]

# Q14. Take a list of names entered by the user (until they type 'done').
#      Then print the list, total count, and names in reverse order.

# Q15. Take a list of marks [45, 78, 90, 33, 67, 88, 55].
#      Print: average, how many passed (>=50), how many failed (<50),
#      and the names of students who scored above average.
#      Students: ["Rahul", "Alice", "Bob", "Charlie", "David", "Eve", "Frank"]

# Write your answers below:
