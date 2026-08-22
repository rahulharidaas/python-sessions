# =============================
# REVISION - File Handling
# =============================

# --- What is File Handling? ---
# File handling allows you to read from and write to files on your computer.
# Python can work with .txt, .csv, .json and other file types.
# We use the built-in open() function to work with files.


# --- Opening a File ---
# open(filename, mode)
#
# Modes:
# "r"  → read   (default) — file must exist
# "w"  → write  — creates file if not exists, OVERWRITES if exists
# "a"  → append — adds to end of file, creates if not exists
# "r+" → read and write


# --- Writing to a File ---
file = open("sample.txt", "w")   # open in write mode
file.write("Hello, World!\n")
file.write("This is file handling in Python.\n")
file.close()                      # always close the file!

print("File written successfully!")


# --- Reading a File ---
file = open("sample.txt", "r")   # open in read mode
content = file.read()             # reads entire file as one string
print(content)
file.close()


# --- Reading Line by Line ---
file = open("sample.txt", "r")
for line in file:
    print(line, end="")           # end="" avoids double newline
file.close()


# --- readline() and readlines() ---
file = open("sample.txt", "r")
print(file.readline())    # reads ONE line
print(file.readline())    # reads NEXT line
file.close()

file = open("sample.txt", "r")
lines = file.readlines()  # reads ALL lines into a LIST
print(lines)              # ['Hello, World!\n', 'This is file handling...\n']
file.close()


# --- with statement (Best Practice) ---
# Automatically closes the file — no need to call file.close()!

with open("sample.txt", "r") as file:
    content = file.read()
    print(content)
# file is automatically closed here!


# --- Appending to a File ---
with open("sample.txt", "a") as file:
    file.write("This line is appended.\n")

# verify
with open("sample.txt", "r") as file:
    print(file.read())


# --- Writing Multiple Lines ---
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]

with open("multiline.txt", "w") as file:
    file.writelines(lines)    # writes a list of strings

with open("multiline.txt", "r") as file:
    print(file.read())


# --- Checking if File Exists ---
import os

if os.path.exists("sample.txt"):
    print("File exists!")
else:
    print("File not found!")


# --- Deleting a File ---
# import os
# os.remove("sample.txt")   # deletes the file


# =============================
# CSV File Handling
# =============================
# CSV = Comma Separated Values — like a spreadsheet/table
# Python has a built-in csv module

import csv

# --- Writing a CSV file ---
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age", "Grade"])      # header row
    writer.writerow(["Rahul", 25, "A"])
    writer.writerow(["Alice", 22, "B"])
    writer.writerow(["Bob", 23, "C"])

print("CSV file written!")

# --- Reading a CSV file ---
with open("students.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)   # each row is a list

# --- Reading as Dictionary ---
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)    # uses first row as keys
    for row in reader:
        print(row["Name"], row["Grade"])


# =============================
# JSON File Handling
# =============================
# JSON = JavaScript Object Notation
# Used to store structured data — like a Python dictionary
# Python has a built-in json module

import json

# --- Writing JSON ---
student = {
    "name": "Rahul",
    "age": 25,
    "marks": [78, 92, 85],
    "city": "Hyderabad"
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)   # indent makes it readable

# json.dump( WHAT_TO_SAVE,  WHERE_TO_SAVE,  HOW_TO_FORMAT )
#             ↑              ↑               ↑
#           student         file            indent=4


print("JSON file written!")

# --- Reading JSON ---
with open("student.json", "r") as file:
    data = json.load(file)              # loads JSON into a dictionary

print(data)
print(data["name"])    # Rahul
print(data["marks"])   # [78, 92, 85]

# --- Writing a list of dictionaries to JSON ---
students = [
    {"name": "Rahul", "age": 25},
    {"name": "Alice", "age": 22},
    {"name": "Bob",   "age": 23}
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

with open("students.json", "r") as file:
    data = json.load(file)
    for student in data:
        print(student["name"], student["age"])


# =============================
# PRACTICE - File Handling
# =============================

# Q1. Write a program that creates a file called "notes.txt"
#     and writes 3 lines of text into it. Then read and print the file.

# Q2. Write a program that appends a new line to "notes.txt"
#     every time it runs. Print the full file after appending.

# Q3. Write a program that reads "notes.txt" and prints:
#     - Total number of lines
#     - Total number of words

# Q4. Write a program that asks the user to enter their name and age.
#     Save this info to a file called "user.txt".
#     Then read and print the file.

# Q5. Write a program that reads a file and counts how many times
#     a specific word appears in it.

# Write your answers below:
