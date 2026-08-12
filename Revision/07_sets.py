# =============================
# REVISION - Sets
# =============================

# --- What is a Set? ---
# A set is an unordered collection of UNIQUE items.
# No duplicates allowed — duplicates are automatically removed.
# Uses {} curly braces like dictionary, but NO key-value pairs.
# Sets are mutable — you can add/remove items.

fruits = {"apple", "banana", "mango", "apple", "banana"}
print(fruits)       # {'apple', 'banana', 'mango'} -> duplicates removed!
print(type(fruits)) # <class 'set'>


# --- Creating a Set ---
# From a list (useful to remove duplicates)
numbers = set([1, 2, 2, 3, 3, 3, 4])
print(numbers)   # {1, 2, 3, 4}

# Empty set — must use set(), not {} (that creates empty dictionary!)
empty = set()
print(type(empty))   # <class 'set'>


# --- Sets are Unordered ---
# Items have no index — you cannot access by position
my_set = {"apple", "banana", "mango"}
# print(my_set[0])   # ERROR! sets don't support indexing


# --- Adding & Removing Items ---
fruits = {"apple", "banana", "mango"}

fruits.add("orange")        # add one item
print(fruits)

fruits.discard("banana")    # remove item (no error if not found)
fruits.remove("apple")      # remove item (gives error if not found)
print(fruits)

fruits.pop()                # removes a random item (sets are unordered)
print(fruits)

fruits.clear()              # removes all items
print(fruits)               # set()


# --- Checking Membership ---
fruits = {"apple", "banana", "mango"}

print("apple" in fruits)    # True
print("grapes" in fruits)   # False


# --- Looping through a Set ---
for fruit in fruits:
    print(fruit)            # order may vary each time!


# --- Set Operations ---
# Sets support mathematical operations like union, intersection, difference

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

# Union — all items from both sets (no duplicates)
print(set1 | set2)           # {1, 2, 3, 4, 5, 6, 7, 8}
print(set1.union(set2))      # same result

# Intersection — only items that exist in BOTH sets
print(set1 & set2)                  # {4, 5}
print(set1.intersection(set2))      # same result

# Difference — items in set1 but NOT in set2
print(set1 - set2)                  # {1, 2, 3}
print(set1.difference(set2))        # same result

# Symmetric Difference — items in either set but NOT in both
print(set1 ^ set2)                           # {1, 2, 3, 6, 7, 8}
print(set1.symmetric_difference(set2))       # same result


# --- Subset & Superset ---
a = {1, 2, 3}
b = {1, 2, 3, 4, 5}

print(a.issubset(b))    # True  -> all items of a are in b
print(b.issuperset(a))  # True  -> b contains all items of a


# --- Common Use Case — Remove Duplicates from a List ---
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
unique = list(set(numbers))
print(unique)   # [1, 2, 3, 4, 5]


# --- Set vs List vs Tuple vs Dictionary ---
# List   -> ordered, mutable, allows duplicates         -> []
# Tuple  -> ordered, immutable, allows duplicates       -> ()
# Set    -> unordered, mutable, NO duplicates           -> {}
# Dict   -> unordered, mutable, key-value pairs         -> {key: value}


# =============================
# PRACTICE - Sets
# =============================

# Q1. Create a set of 5 fruits. Add 2 new fruits, remove 1 fruit.
#     Print the final set.

# Q2. Take a list with duplicates [1, 2, 2, 3, 3, 3, 4, 4, 5].
#     Remove duplicates using a set and print the result.

# Q3. Take two sets of students who like cricket and football.
#     Print: students who like both, students who like only cricket,
#     students who like either sport.

# Q4. Take a sentence from the user.
#     Print all unique words in the sentence.

# Q5. Take two sets of numbers.
#     Print their union, intersection and difference.

# Write your answers below:


