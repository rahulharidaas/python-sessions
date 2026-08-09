# =============================
# REVISION - Strings
# =============================

# --- What is a String? ---
# A string is a sequence of characters enclosed in quotes.
# You can use single, double, or triple quotes.

name = 'Rahul'
city = "Hyderabad"
bio = """I am Rahul.
I am learning Python."""   # triple quotes allow multi-line strings

print(name, city)
print(bio)


# --- Accessing Characters (Indexing) ---
# Each character in a string has an index starting from 0.
# Negative index counts from the end.

word = "Python"
#        P  y  t  h  o  n
# index: 0  1  2  3  4  5
# neg:  -6 -5 -4 -3 -2 -1

print(word[0])    # P  -> first character
print(word[-1])   # n  -> last character
print(word[2])    # t


# --- Slicing ---
# Extract a part of a string using [start:stop:step]
# stop index is NOT included

print(word[0:3])   # Pyt   -> index 0,1,2
print(word[2:])    # thon  -> from index 2 to end
print(word[:4])    # Pyth  -> from start to index 3
print(word[::2])   # Pto   -> every 2nd character
print(word[::-1])  # nohtyP -> reverse the string


# --- String Functions ---
text = "  hello world  "

print(text.upper())          # HELLO WORLD
print(text.lower())          # hello world
print(text.strip())          # removes spaces from both ends
print(text.strip().title())  # Hello World
print(text.strip().replace("world", "Python"))  # hello Python

sentence = "apple,banana,mango"
print(sentence.split(","))   # ['apple', 'banana', 'mango'] -> splits into a list

words = ["apple", "banana", "mango"]
print(",".join(words))       # apple,banana,mango -> joins a list into string


# --- String Methods for Checking ---
print("hello".startswith("he"))   # True
print("hello".endswith("lo"))     # True
print("hello".find("ll"))         # 2 -> index where "ll" starts
print("hello".count("l"))         # 2 -> how many times "l" appears
print("hello123".isalnum())       # True -> only letters and numbers
print("hello".isalpha())          # True -> only letters
print("123".isdigit())            # True -> only digits


# --- f-strings (Formatted Strings) ---
# The easiest way to embed variables inside strings

name = "Rahul"
age = 25
print(f"My name is {name} and I am {age} years old.")
print(f"Next year I will be {age + 1}.")   # you can do math inside {}


# --- String is Immutable ---
# You cannot change a character in a string directly.
# You must create a new string.

word = "Python"
# word[0] = "J"  -> this would give an error!
word = "J" + word[1:]   # correct way -> "Jython"
print(word)