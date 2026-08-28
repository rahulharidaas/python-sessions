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

class TodoList:
    def __init__(self):
        self.task=[]
    def add_task(self, item):
      self.task.append(item)
    def remove_task(self, item):
       if item in self.task:
          self.task.remove(item)
          print("Item has been removed")
       else:
          print("item not  found")
    def show_task(self):
       for index , item in enumerate(self.task,1):
          print(f"{index} . {item}")


todo = TodoList()
todo.add_task("Buy milk")
todo.add_task("Do laundry")
todo.add_task("Study Python")
todo.show_task()
todo.remove_task("Do laundry")
todo.show_task()

    

# Q13. Create a class Movie with title, director, rating (0-10).
#      Add methods:
#      - is_good()    → returns True if rating >= 7, else False
#      - display()    → prints all details + "Good movie!" or "Average movie"


class Movie:
    def __init__(self, title, director , rating):
        self.title=title
        self.director=director
        self.rating=rating

    def is_good(self):
        if self.rating >= 9:
            return True 
        else:
            return False
    def display(self):
        print(f"{self.title} -{self.director}-{self.rating}")
        if self.is_good() is True:
            print("Good Movie")
        else:
            print("Average Movie")

m1 = Movie("Interstellar", "Christopher Nolan", 9)
m2 = Movie("Cats", "Tom Hooper", 3)

m1.display()
m2.display()


# Q14. Create a class Wallet with owner and balance.
#      Add methods:
#      - add_money(amount)   → adds to balance
#      - spend(amount)       → subtracts if enough balance, else "Insufficient funds"
#      - transfer(amount, other_wallet) → moves money from this wallet to another
#      - display()           → prints owner and balance


class Wallet:
    def __init__(self, owner ,balance):
        self.owner=owner
        self.balance=balance
    def add_money(self, amount):
        self.balance+=amount
    def spend(self , amount):
        if amount>self.balance:
            print("Insufficient fund")
        else:
         self.balance-=amount
    def transfer(self,amount, other_wallet):
        if amount>self.balance:
                    print("Insufficient fund")
        else:
            self.balance-=amount
            other_wallet.balance+=amount
            print("Amount has been transferred")
    def display(self):
        print(f"{self.owner}-{self.balance}")

w1 = Wallet("Rahul", 1000)
w2 = Wallet("Alice", 500)
w1.transfer(300, w2)
w1.display()
w2.display()


# Q15. Create a class Classroom with subject and a dictionary of students and marks.
#      (starts with empty dictionary)
#      Add methods:
#      - add_student(name, marks)  → adds to dictionary
#      - top_student()             → returns name with highest marks
#      - class_average()           → returns average of all marks
#      - pass_list()               → prints names of students with marks >= 50


class Classroom:
    def __init__(self, subject):
        self.subject=subject
        self.student={}

    def add_student(self, name ,mark):
        self.student[name]=mark
    def top_student(self):
        return max(self.student, key=self.student.get)
    def class_average(self):
        return sum(self.student.values())/len(self.student)
    def pass_list(self):
        for name , marks in self.student.items():
            if marks >=50:
                print(name)



c1 = Classroom("Math")
c1.add_student("Rahul", 85)
c1.add_student("Alice", 42)
c1.add_student("Bob", 91)
c1.add_student("Riya", 38)

print(c1.top_student())
print(c1.class_average())
c1.pass_list()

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
