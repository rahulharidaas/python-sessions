# Create a class Classroom with subject and a dictionary of students and marks.
# (starts with empty dictionary)
# - add_student(name, marks)  → adds to dictionary
# - top_student()             → returns name with highest marks
# - class_average()           → returns average of all marks
# - pass_list()               → prints names of students with marks >= 50



# class Vehicle:
#     def __init__(self, brand, speed):
#         self.brand=brand 
#         self.speed=speed 
#     def move(self):
#         print(f"{self.brand} is moving at {self.speed}km/h")
# class Car(Vehicle):
#     def honk(self):
#         print(f"{self.brand} goes beep beep")

# v1=Car("Honda", 180)
# v1.move()
# v1.honk()





# class Shape:
#     def draw(self):
#         print("Drawing a shape")
# class Circle(Shape):
#     def draw(self):
#         print("Drawing a circle")
# class Rectangle(Shape):
#     def draw(self):
#         print("Drawing a Rectangle")


# s=Shape()
# c=Circle()
# r=Rectangle()

# s.draw()
# c.draw()
# r.draw()


# class Person:
#     def __init__(self, name , age):
#         self.name=name
#         self.age=age
# class Student(Person):
#     def __init__(self, name , age, grade):
#         self.grade=grade
#         self.name=name
#         self.age=age
#     def display(self):
#         print(f"{self.name}-{self.age}-{self.grade}")

# p=Person("rahul", 38)
# s=Student("rahul", 38,"A")
# s.display()


# class Animal:                       # Parent class
#     def __init__(self, name):
#         self.name = name

#     def eat(self):
#         print(f"{self.name} is eating")

#     def speak(self):
#         print(f"{self.name} makes a sound")

# class Dog(Animal):                  # Child class — inherits from Animal
#     def speak(self):
#         print(f"{self.name} says: Woof!")

# d = Dog("Bruno")
# d.eat()     # Bruno is eating   ← from Animal, not written in Dog!
# d.speak()   # Bruno makes a sound ← from Animal



# class Animal:
#     def __init__(self, name):
#         self.name=name
#     def eat(self):
#         print(f"{self.name} is eating veg ")
#     def sound(self):
#         print(f"{self.name} is making sound")

# class Dog(Animal):
#     def eat(self):
#         print(f"{self.name} can eat chicken")

# d=Dog("Bruno")
# d.eat()

# a=Animal("Charlie")
# a.eat()


# class Vehicle:
#     def __init__(self, name, speed):
#         self.name=name
#         self.speed=speed
#     def info(self):
#         print(f"{self.name}- {self.speed}")
# class Bike(Vehicle):
#     def wheelie(self):
#         print("doing a wheelie")
#     def info(self):
#         print("i have changed the data")

# b=Bike("Honda", 20)
# b.info()
# b.wheelie()





# class Animal:
#     def __init__(self, name):
#         self.name = name

# class Dog(Animal):
#     def __init__(self, name, breed):    # Dog needs breed
#         self.name = name
#         self.breed = breed

# class Cat(Animal):
#     def __init__(self, name, color):    # Cat needs color
#         self.name = name
#         self.color = color

# class Bird(Animal):
#     pass                                # Bird needs nothing extra — no __init__

# d = Dog("Bruno", "Labrador")
# c = Cat("Whiskers", "White")
# b = Bird("Tweety")                     # uses Animal's __init__



# class Employee:
#     def __init__(self,name, salary):
#         self.name=name
#         self.salary=salary
#     def display(self):
#         print(f"{self.name} -{self.salary}")
# class Manager(Employee):
#     def __init__(self, name, salary , department):
#         self.name=name
#         self.salary=salary
#         self.department=department
#     def display(self):
#         print(f"{self.name}- {self.salary} -{self.department}")
# class Intern(Employee):
#     def __init__(self, name , salary , duration):
#         self.name=name
#         self.salary=salary
#         self.duration=duration
#     def display(self):
#         print(f"{self.name} - {self.salary}-{self.duration} Months ")

# e = Employee("Rahul", 50000)
# m = Manager("Alice", 80000, "IT")
# i = Intern("Bob", 15000, 6)

# e.display()
# m.display()
# i.display()

# class LibraryItem:

#     def __init__(self, title , author):
#         self.title=title 
#         self.author=author
#     def info(self):
#         print(f"{self.title} -{self.author }")

# class Book(LibraryItem):
#     def __init__(self, title, author, pages):
#         self.title=title
#         self.author=author
#         self.pages=pages 
#     def info(self):
#         print(f"{self.title}-{self.author}-{self.pages}")
# class Magazine(LibraryItem):
#     def __init__(self, title, author, issue_number):
#             self.title=title
#             self.author=author
#             self.issue_number=issue_number
#     def info(self):
#         print(f"{self.title}-{self.author}-{self.issue_number}")


# l=LibraryItem("odyssey", "nolan")
# l.info()

# b=Book("Morning Saga", "Loiuse", 40)
# b.info()



# class Account:
#     def __init__(self, owner, balance):
#         self.owner=owner
#         self.balance=balance 
# class SavingsAccount(Account):
#     def __init__(self, owner, balance, minimum_balance):
#         self.owner=owner
#         self.balance=balance
#         self.minimum_balance=minimum_balance
#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insuffficient Balance")
#         elif self.balance-amount<self.minimum_balance:
#             print("Cannot go below minimum balance!")
#         else:
#             self.balance-=amount

            
# class CurrentAccount(Account):

#     def __init__(self, owner, balance,overdraft ):
#         self.owner=owner
#         self.balance=balance
#         self.overdraft=overdraft
#     def withdraw(self, amount):
#         if self.balance-amount < -self.overdraft:
#             print("Overdraft limit exceeded")
#         else:
#             self.balance-=amount


# s = SavingsAccount("Rahul", 10000, 2000)
# s.withdraw(11000)    # Cannot go below minimum balance!
# s.withdraw(5000)    # works

# c = CurrentAccount("Alice", 1000, 500)
# c.withdraw(1400)    # works (goes to -400, within overdraft)
# c.withdraw(200)     # Overdraft limit exceeded!




# class Staff:
#     def __init__(self, name, department, salary):
#         self.name = name
#         self.department = department
#         self.salary = salary

#     def display(self):
#         print(f"{self.name} - {self.department} - {self.salary}")

#     def give_raise(self, percent):
#         amount = self.salary * percent / 100
#         self.salary += amount


# class Teacher(Staff):
#     def __init__(self, name, department, salary, subject):
#         self.name = name
#         self.department = department
#         self.salary = salary
#         self.subject = subject

#     def display(self):
#         print(f"{self.name} - {self.department} - {self.salary} - {self.subject}")


# class Principal(Staff):
#     def __init__(self, name, department, salary, years_of_exp):
#         self.name = name
#         self.department = department
#         self.salary = salary
#         self.years_of_exp = years_of_exp

#     def display(self):
#         print(f"{self.name} - {self.department} - {self.salary} - {self.years_of_exp} years")


# t = Teacher("Rahul", "Science", 50000, "Physics")
# t.display()
# t.give_raise(10)
# t.display()

# p = Principal("Alice", "Admin", 90000, 15)
# p.display()
# p.give_raise(5)
# p.display()



# class Person:
#     def __init__(self, name, age):
#         self.name=name 
#         self.age=age
#     def display(self):
#         print(f"{self.name}-{self.age}")
# class Student(Person):
#     def __init__(self, name , age, grade):
#      super().__init__(name , age )
#      self.grade=grade
#     def display(self):
#        print(f"{self.name}-{self.age}-{self.grade}")


# s1 = Student("Rahul", 25, "A")
# s1.display()



# class Vehicle:
#     def __init__(self, brand , speed):
#         self.brand=brand
#         self.speed=speed
#     def display(self):
#         print(f"{self.brand}-{self.speed}")
# class Car(Vehicle):
#     def __init__(self, brand , speed , color):
#         super().__init__(brand , speed)
#         self.color=color
#     def display(self):
#         print(f"{self.brand}-{self.speed}-{self.color}")


# c=Car("honda", 120, "blue")
# c.display()


# class Animal:
#     def __init__(self,name):
#         self.name=name
#     def speak(self):
#         print(f"{self.name} makes as sound")
# class Dog(Animal):
#     def __init__(self,name , breed):
#         super().__init__(name)
#         self.breed=breed
#     def speak(self):
#         super().speak()
#         print(f"{self.name} is a {self.breed} says woof!")

# d = Dog("Bruno", "Labrador")
# d.speak()



# class BankAccount:
#     def __init__(self, owner , balance):
#         self.owner=owner 
#         self.balance=balance
#     def deposit(self, amount):
#         self.balance+=amount
#     def display(self):
#         print(f"{self.owner}-{self.balance}")
# class SavingsAccount(BankAccount):
#     def __init__(self, owner, balance , interest_rate):
#         super().__init__(owner, balance)
#         self.interest_rate=interest_rate
    
#     def add_interest_rate(self):
#         interest=self.balance *  self.interest_rate/100
#         self.balance+=interest
    

# s=SavingsAccount("rahul", 10000, 5)
# s.deposit(10000)
# s.display()
# s.add_interest_rate()
# s.display()
    

# class Employee:
#     def __init__(self , name , department , salary):
#         self.name= name
#         self.department=department 
#         self.salary=salary
#     def display(self):
#         print(f"{self.name}- {self.department} -{self.salary}")
# class Manager(Employee):
#     def __init__(self, name , department , salary, team_size):
#         super().__init__( name, department , salary )
#         self.team_size=team_size
#     def display(self):
#         super().display()
#         print(f"Manages a team of {self.team_size}") 

# class Intern(Employee):
#     def __init__(self, name , department , salary, duration):
#         super().__init__( name, department , salary )
#         self.duration=duration
#     def display(self):
#             super().display()
#             print(f"internship duration {self.duration}")

# m = Manager("Alice", "IT", 80000, 5)
# i = Intern("Bob", "HR", 15000, 6)

# m.display()
# i.display()





# class Dog:
#     def speak(self):
#         print("Dogs says woof")
# class Cat:
#     def speak(self):
#         print("cat says meow")

# pets=[Dog(), Cat()]
# for p in pets:
#     p.speak()
    




# Q15. Create a parent class Discount with price.
#      Add apply_discount() that returns price unchanged.
#      Create child classes SeasonalDiscount (10% off),
#      MemberDiscount (20% off), ClearanceDiscount (50% off).
#      Each overrides apply_discount() with correct calculation.
#      Store in a list, loop through and print original price and discounted price.

# class Discount:
#     def __init__(self,price):
#         self.price=price
#     def apply_discount(self):
#         print (self.price)
# class SeasonalDiscount(Discount):
#     def apply_discount(self):
#         print(self.price * 0.10)

# class MemberDiscount(Discount):
#     def apply_discount(self):
#             print (self.price * 0.20)


# class  ClearanceDiscount(Discount):
#       def apply_discount(self):
#                  print(self.price * 0.50)


# disc=[SeasonalDiscount(1000),MemberDiscount(1000), ClearanceDiscount(1000)]
# for d in disc:
#      d.apply_discount()


# class Food:
#     def __init__(self, name , price):
#         self.name=name
#         self.price=price
#     def calories(self):
#         return 0
#     def display(self):
#         print(f"{self. name}  - {self.price} - {self.calories()}")
# class Pizza(Food):
#     def calories(self):
#         return 300
# class Burger(Food):
#     def calories(self):
#         return 250

# items=[Pizza("Dominos", 2000), Burger("KFC", 300)]
# for item in items:
#     item.display()


# class Game:
#     def __init__(self, title):
#         self.title=title
#     def start(self):
#             print(self.title)
#     def score(self,level):
#         return 0
# class ActionGame(Game):
#     def score(self, level):
#         return level * 100
# class PuzzleGame(Game):
#     def score(self, level):
#         return level * 50
# class RacingGame(Game):
#     def score(self, level):
#         return level * 75



# games=[ActionGame("Kiing kong"), PuzzleGame("Puzzle"), RacingGame("racecar")]
# for game in games:
#     print(f"{game.title}-{game.score(5)}")


from abc import ABC, abstractmethod
# Q1. Create an abstract class Shape with abstract method area().
#     Create child classes Circle (radius) and Rectangle (width, height).
#     Each implements area() with correct formula.
#     Create objects and print area of each.

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self, radius):
        self.radius=radius
    def area(self):
        area=3.14 * self.radius * self.radius
        return area
class Rectangle(Shape):
    def __init__(self, width , height):
        self.width=width
        self.height=height
    def area(self):
        area=self.width * self.height
        return area

items=[Circle(5), Rectangle(3,4)]

for item in items:
    print(item.area())
