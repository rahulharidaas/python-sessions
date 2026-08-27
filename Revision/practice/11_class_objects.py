# =============================
# PRACTICE - OOP (Classes & Objects)
# =============================

# Q1. Create a class Person with name, age, city.
#     Add a method greet() that prints:
#     "Hi! I am Rahul, 25 years old from Hyderabad."

# Q2. Create a class Rectangle with width and height.
#     Add methods:
#     - area()      → returns width x height
#     - perimeter() → returns 2 x (width + height)

# Q3. Create a class BankAccount with owner and balance.
#     Add methods:
#     - deposit(amount)  → adds to balance
#     - withdraw(amount) → subtracts from balance, check sufficient funds
#     - get_balance()    → prints current balance

# Q4. Create a class Student with name, age, marks (list).
#     Add methods:
#     - average()  → returns average marks
#     - result()   → prints "Pass" if average >= 50, else "Fail"
#     - display()  → prints all student details

# Q5. Create a class Employee with name, department, salary.
#     Add methods:
#     - raise_salary(percent) → increases salary by given percent
#     - display()             → prints all employee details

# Q6. Create a class Counter with count starting at 0.
#     Add methods:
#     - increment() → adds 1
#     - decrement() → subtracts 1
#     - reset()     → sets count back to 0
#     - get_count() → returns current count

# Q7. Create a class Library with a list of books.
#     Add methods:
#     - add_book(book)    → adds book to list
#     - remove_book(book) → removes book from list
#     - show_books()      → prints all books

# Q8. Create a class Temperature with value in Celsius.
#     Add methods:
#     - to_fahrenheit() → returns (celsius * 9/5) + 32
#     - to_kelvin()     → returns celsius + 273.15
#     - display()       → prints all three values

# Q9. Create a class ShoppingCart with an empty list of items.
#     Add methods:
#     - add_item(name, price)  → adds item as dictionary
#     - remove_item(name)      → removes item by name
#     - total()                → returns total price of all items
#     - show_cart()            → prints all items and prices
class ShoppingCart:
    def __init__(self):
        self.items={}

    def add_item(self, name, price):
        self.items[name]=price

    def remove_item(self, name):
        if name in self.items:
            del self.items[name]
        else:
            print("item not  found")
    def total(self):
        return sum(self.items.values())
    def show_cart(self):
        for key , values in self.items.items():
            print(f"{key}-{values}")    


cart = ShoppingCart()
cart.add_item("Apple", 50)
cart.add_item("Milk", 30)
cart.show_cart()
print(cart.total())


# Q10. Create a class Student with name and a list of subjects and marks.
#      Add methods:
#      - add_mark(subject, mark) → adds to dictionary
#      - highest()               → returns subject with highest mark
#      - lowest()                → returns subject with lowest mark
#      - display()               → prints all subjects and marks

# =============================
# MORE PRACTICE - Classes & Objects (Medium)
# =============================

# Q11. Create a class Circle with radius.
#      Add methods:
#      - area()         → returns 3.14 * radius * radius
#      - circumference() → returns 2 * 3.14 * radius
#      - is_bigger(other) → compares two circles, prints which is bigger

# Q12. Create a class TodoList with an empty list of tasks.
#      Add methods:
#      - add_task(task)     → adds task to list
#      - complete_task(task) → removes task if exists, else "Task not found"
#      - show_tasks()       → prints all pending tasks with numbering (1. task1, 2. task2)
#      - count()            → returns number of pending tasks

# Q13. Create a class Movie with title, director, rating (0-10).
#      Add methods:
#      - is_good()    → returns True if rating >= 7, else False
#      - display()    → prints all details + "Good movie!" or "Average movie"

# Q14. Create a class Wallet with owner and balance.
#      Add methods:
#      - add_money(amount)   → adds to balance
#      - spend(amount)       → subtracts if enough balance, else "Insufficient funds"
#      - transfer(amount, other_wallet) → moves money from this wallet to another
#      - display()           → prints owner and balance

# Q15. Create a class Classroom with subject and a dictionary of students and marks.
#      (starts with empty dictionary)
#      Add methods:
#      - add_student(name, marks)  → adds to dictionary
#      - top_student()             → returns name with highest marks
#      - class_average()           → returns average of all marks
#      - pass_list()               → prints names of students with marks >= 50

# =============================
# PRACTICE - Encapsulation
# =============================

# Q11. Create a class Person with name (public) and age (private).
#      Add methods:
#      - get_age()      → returns age
#      - set_age(age)   → updates age only if age > 0, else print "Invalid age!"
#      - display()      → prints name and age

# Q12. Create a class BankAccount with owner (public) and balance (private).
#      Add methods:
#      - deposit(amount)   → adds to balance (only if amount > 0)
#      - withdraw(amount)  → subtracts from balance (check sufficient funds)
#      - get_balance()     → returns balance
#      Try printing __balance directly — see the error!

# Q13. Create a class Student with name (public) and marks (private).
#      Add methods:
#      - get_marks()        → returns marks
#      - set_marks(marks)   → updates only if 0 <= marks <= 100, else "Invalid marks!"
#      - display()          → prints name and marks

# Q14. Create a class Employee with name (public), salary (private).
#      Add methods:
#      - get_salary()          → returns salary
#      - give_raise(percent)   → increases salary by percent (only if percent > 0)
#      - display()             → prints name and salary

# Q15. Create a class Product with name (public), price (private), stock (private).
#      Add methods:
#      - get_price()        → returns price
#      - set_price(price)   → updates only if price > 0
#      - get_stock()        → returns stock
#      - sell(quantity)     → reduces stock by quantity (check if enough stock)
#      - display()          → prints name, price, stock

# Write your answers below:



class Student:
    def __init__(self, name, subjects):
        self.name=name
        self.subjects=subjects
    def add_mark(self, subject, mark):
        self.subjects[subject]=mark
    def highest(self):
        return max(self.subjects, key=self.subjects.get)
    def lowest(self):
        return min(self.subjects, key=self.subjects.get)

    def display(self):
        for key, values in self.subjects.items():
            print(f"{key}-{values}")

s1 = Student("Rahul", {"Math": 85, "Science": 90, "English": 78})

print(s1.highest())
print(s1.lowest())
s1.display()


salaries = {"Rahul": 50000, "Alice": 75000, "Bob": 60000}

print(max(salaries, key=salaries.get))
# 1. salaries gives keys    → "Rahul", "Alice", "Bob"
# 2. salaries.get() fetches → 50000,   75000,   60000
# 3. max() compares         → 75000 is biggest
# 4. max() returns          → "Alice"
