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





class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):    # Dog needs breed
        self.name = name
        self.breed = breed

class Cat(Animal):
    def __init__(self, name, color):    # Cat needs color
        self.name = name
        self.color = color

class Bird(Animal):
    pass                                # Bird needs nothing extra — no __init__

d = Dog("Bruno", "Labrador")
c = Cat("Whiskers", "White")
b = Bird("Tweety")                     # uses Animal's __init__
