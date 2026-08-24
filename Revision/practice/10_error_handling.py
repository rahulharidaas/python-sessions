# =============================
# PRACTICE - Error Handling
# =============================

# Q1. Ask the user to enter two numbers and divide them.
#     Handle ZeroDivisionError and ValueError.



try:
 number=int(input("Enter your  number : "))

 print(10/number)

except ZeroDivisionError:
 print("Cannot devide by zero")

except ValueError:
 print("Please enter a valid number")

# Q2. Ask the user to enter a number.
#     Keep asking until they enter a valid number.
#     Use while loop + try/except.


while True:
 try:
  number=int(input("Enter your  number : "))
  break



 except ValueError:
      print("Please enter a valid number")
print(f"entered a valid number.{number}")


# Q3. Create a list [10, 20, 30].
#     Ask the user to enter an index.
#     Print the item at that index.
#     Handle IndexError if index is out of range.

number=[10, 20, 30]

while True:
 try:
    index=int(input("enter the index number : "))
    print(number[index])
    break

 except IndexError:
    print("Index is out of range")

# Q4. Create a dictionary of countries and capitals.
#     Ask user to enter a country name.
#     Print its capital.
#     Handle KeyError if country not found.


countries = {
    "india": "New Delhi",
    "usa": "Washington",
    "uk": "London",
    "japan": "Tokyo"
}

while True:
    try:
        data=input("Enter the country : ").lower()
        
        print(f"capital is {countries[data]}")
        break

    except KeyError:

        print("Key not found")

# Q5. Try to open a file that doesn't exist.
#     Handle FileNotFoundError and print a friendly message.


try:
    with open("mynote.text","r") as file:
       content=file.read()
       print(content)
except FileNotFoundError:
   print("File not found")

# Q6. Write a function divide(a, b) that returns a/b.
#     Handle ZeroDivisionError inside the function.
#     Call it with different values and print results.

def division(a, b):
 try:
     return a/b

 except ZeroDivisionError:
   return "cannot devide by zero"


result=division(5,0)
print(result)


# Q7. Ask the user to enter their age.
#     If age is negative or above 150 → raise ValueError with a message.
#     Handle the error and print the message.

# Q8. Ask the user to enter a number.
#     Print its square root.
#     Handle ValueError if negative number is entered.
#     (Hint: square root of negative number is invalid)

# Q9. Create a list of marks [45, 78, 90, 33, 67].
#     Ask user to enter an index.
#     Print the mark at that index.
#     Keep asking until user enters a valid index.
#     Handle IndexError and ValueError.

# Q10. Try to read a file.
#      If file doesn't exist → create it with default content.
#      Then read and print the file.

# Write your answers below:
