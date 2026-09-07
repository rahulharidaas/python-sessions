# =============================
# REVISION - OOP (Object Oriented Programming)
# =============================

# --- What is OOP? ---
# OOP is a way of writing code by grouping related data and functions together.
# Instead of loose variables and functions, you create OBJECTS.
# An object has:
#   - Attributes (data)  → name, age, balance
#   - Methods (actions)  → deposit(), withdraw(), greet()


# =============================
# 1. Classes & Objects
# =============================

# A CLASS is a blueprint — like a template.
# An OBJECT is created from that blueprint — the real thing.

# Blueprint (class):
class Dog:
    def __init__(self, name, age):    # __init__ runs when object is created
        self.name = name              # attribute
        self.age = age                # attribute

    def bark(self):                   # method
        print(f"{self.name} says: Woof!")

# Creating objects from the class:
dog1 = Dog("Bruno", 3)
dog2 = Dog("Max", 5)

print(dog1.name)    # Bruno
print(dog2.age)     # 5
dog1.bark()         # Bruno says: Woof!
dog2.bark()         # Max says: Woof!


# =============================
# 2. __init__ and self
# =============================

# __init__ → constructor — runs automatically when object is created
# self     → refers to the current object being created

class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def introduce(self):
        print(f"I am {self.name}, {self.age} years old. Grade: {self.grade}")

s1 = Student("Rahul", 25, "A")
s2 = Student("Alice", 22, "B")

s1.introduce()   # I am Rahul, 25 years old. Grade: A
s2.introduce()   # I am Alice, 22 years old. Grade: B


# =============================
# 3. __str__ method
# =============================

# __str__ defines what prints when you print an object

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student: {self.name}, Age: {self.age}"

s = Student("Rahul", 25)
print(s)    # Student: Rahul, Age: 25  (uses __str__)


# =============================
# 4. Encapsulation
# =============================

# Encapsulation = hiding data inside a class
# Use _ (protected) or __ (private) to restrict access

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance    # private — cannot access directly outside

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient funds!")
        else:
            self.__balance -= amount

    def get_balance(self):          # controlled access via method
        return self.__balance

acc = BankAccount("Rahul", 1000)
acc.deposit(500)
acc.withdraw(200)
print(acc.get_balance())    # 1300
# print(acc.__balance)      # ERROR! private variable


# =============================
# 5. Inheritance
# =============================

# Inheritance = child class gets all attributes and methods of parent class
# Syntax: class Child(Parent):

class Animal:                       # Parent class
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def speak(self):
        print(f"{self.name} makes a sound")

class Dog(Animal):                  # Child class — inherits from Animal
    def bark(self):
        print(f"{self.name} says: Woof!")

d = Dog("Bruno")
d.eat()     # Bruno is eating   ← from Animal, not written in Dog!
d.speak()   # Bruno makes a sound ← from Animal
d.bark()    # Bruno says: Woof! ← Dog's own method


# =============================
# 5b. Method Overriding
# =============================

# Child class can REPLACE a parent method with its own version

class Animal:
    def speak(self):
        print("Animal makes a sound")

class Dog(Animal):
    def speak(self):                # overrides parent's speak()
        print("Dog says Woof!")

class Cat(Animal):
    def speak(self):                # overrides parent's speak()
        print("Cat says Meow!")

a = Animal()
d = Dog()
c = Cat()

a.speak()   # Animal makes a sound
d.speak()   # Dog says Woof!
c.speak()   # Cat says Meow!




# =============================
# 5c. Child class with its own __init__
# =============================

# If child needs extra attributes, define its own __init__

class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

class Dog(Animal):
    def __init__(self, name, breed):    # extra attribute: breed
        self.name = name                # repeating Animal's work (use super() to avoid this)
        self.breed = breed

    def info(self):
        print(f"{self.name} - {self.breed}")

d = Dog("Bruno", "Labrador")
d.eat()    # Bruno is eating  ← from Animal
d.info()   # Bruno - Labrador ← Dog's own method


# =============================
# 5d. MRO — Method Resolution Order
# =============================

# When you call a method, Python searches in this order:
# 1. Child class first
# 2. Parent class next
# 3. AttributeError if not found anywhere

class Animal:
    def eat(self):
        print("eating")

class Dog(Animal):
    def bark(self):
        print("woof")

d = Dog("Bruno")
d.bark()   # found in Dog → uses Dog's version
d.eat()    # not in Dog → goes to Animal → found → uses Animal's version
# d.fly()  # not in Dog, not in Animal → AttributeError!

# See the MRO of any class:
print(Dog.__mro__)
# (<class 'Dog'>, <class 'Animal'>, <class 'object'>)


# =============================
# 6. super()
# =============================

# super() avoids repeating parent's code in child

# --- Without super() — repetition ---
class Dog_old(Animal):
    def __init__(self, name, breed):
        self.name = name    # repeating Animal's work
        self.breed = breed

# --- With super() — clean ---
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)   # calls Animal's __init__ → sets name and age
        self.breed = breed            # only add the extra attribute

    def info(self):
        print(f"{self.name}, Age: {self.age}, Breed: {self.breed}")

d = Dog("Bruno", 3, "Labrador")
d.info()    # Bruno, Age: 3, Breed: Labrador


# --- super() to call parent method (not just __init__) ---

class Animal:
    def speak(self):
        print("Animal makes a sound")

class Dog(Animal):
    def speak(self):
        super().speak()           # calls Animal's speak() first
        print("Dog says Woof!")   # then adds its own

d = Dog()
d.speak()
# Animal makes a sound
# Dog says Woof!

# Summary:
# super().__init__(...) → calls parent's constructor
# super().method()      → calls parent's method


# =============================
# 7. Polymorphism
# =============================

# Polymorphism = same method name, different behaviour depending on the object
# Real power: loop through different objects, call same method on all

class Dog:
    def speak(self):
        print("Woof!")

class Cat:
    def speak(self):
        print("Meow!")

class Cow:
    def speak(self):
        print("Moo!")

animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.speak()    # same method call — different output each time!
# Woof!
# Meow!
# Moo!


# --- Polymorphism with inheritance ---

class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

shapes = [Circle(5), Rectangle(4, 6)]

for shape in shapes:
    print(shape.area())   # same method, different result!
# 78.5
# 24


# =============================
# 8. Abstract Classes
# =============================

# Abstract class = a class that cannot be created directly
# It is a BLUEPRINT for other classes
# Forces every child class to implement certain methods

# Why use it?
# Without abstract class — child class can forget to implement a method
# With abstract class — Python throws an error if child forgets

from abc import ABC, abstractmethod

# --- Basic Example ---

class Shape(ABC):                   # inherits from ABC → becomes abstract
    @abstractmethod
    def area(self):                 # abstract method — child MUST implement this
        pass

    @abstractmethod
    def perimeter(self):            # another abstract method
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):                 # implementing abstract method
        return 3.14 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14 * self.radius

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

# s = Shape()       # ERROR! Cannot create object from abstract class
c = Circle(5)
r = Rectangle(4, 6)

print(c.area())       # 78.5
print(r.perimeter())  # 20


# --- What happens if child forgets to implement? ---

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

    # perimeter() not implemented!

# t = Triangle(3, 4)   # ERROR! Triangle missing perimeter() — Python won't allow it


# --- Abstract class CAN have regular methods too ---

class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def speak(self):                # child must implement this
        pass

    def breathe(self):              # regular method — child gets it for free
        print(f"{self.name} is breathing")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} says Woof!")

d = Dog("Bruno")
d.speak()       # Bruno says Woof!
d.breathe()     # Bruno is breathing  ← inherited from Animal

# Summary:
# ABC             → makes a class abstract
# @abstractmethod → marks a method that child MUST implement
# Regular methods in abstract class → inherited as usual
# Cannot create object of abstract class directly


# =============================
# 9. Class Variables
# =============================

# Class variable = shared across ALL objects of the class

class Student:
    school = "Python Academy"       # class variable — shared by all

    def __init__(self, name):
        self.name = name            # instance variable — unique per object

s1 = Student("Rahul")
s2 = Student("Alice")

print(s1.school)    # Python Academy
print(s2.school)    # Python Academy
print(Student.school)  # Python Academy — access via class name

Student.school = "New Academy"   # change for ALL objects
print(s1.school)    # New Academy
print(s2.school)    # New Academy


# =============================
# PRACTICE - OOP
# =============================

# Q1. Create a class Car with attributes: brand, model, year.
#     Add a method display() that prints all details.
#     Create 2 car objects and call display().

# Q2. Create a class BankAccount with:
#     - balance (private)
#     - deposit(amount) method
#     - withdraw(amount) method — check if sufficient funds
#     - get_balance() method

# Q3. Create a parent class Animal with speak() method.
#     Create child classes Dog, Cat, Cow — each overrides speak().
#     Loop through a list of animals and call speak() on each.

# Q4. Create an abstract class Shape with abstract method area().
#     Create Circle and Rectangle classes that implement area().

# Q5. Create a class Student with a class variable school_name.
#     Each student has name and marks.
#     Add a method result() that prints pass/fail based on marks.

# Write your answers below:
