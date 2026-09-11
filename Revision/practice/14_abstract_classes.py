# =============================
# PRACTICE - Abstract Classes
# =============================

from abc import ABC, abstractmethod


# --- EASY (Q1-Q5) ---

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

# Q2. Create an abstract class Animal with abstract method speak().
#     Create child classes Dog, Cat, Cow — each implements speak().
#     Store in a list and loop calling speak() on each.

# Q3. Create an abstract class Vehicle with abstract method fuel_type().
#     Create child classes Car, Bike, Truck — each implements fuel_type()
#     returning what fuel it uses ("Petrol", "Diesel", "Electric").
#     Store in a list, loop through and print fuel_type() of each.

# Q4. Create an abstract class Employee with abstract method calculate_pay().
#     Create child classes FullTime (salary per month) and
#     PartTime (hourly_rate * hours_worked).
#     Each implements calculate_pay().
#     Create objects and print pay for each.

# Q5. Create an abstract class Notification with abstract method send().
#     Add a regular method log() that prints "Logging notification..." — in parent.
#     Create child classes SMS, Email — each implements send().
#     Create objects, call send() and log() on each.
#     (log() should work without implementing in child)


# --- MEDIUM (Q6-Q10) ---

# Q6. Create an abstract class Shape with two abstract methods: area() and perimeter().
#     Create child classes Circle and Rectangle — each implements both.
#     Store in a list, loop through and print area and perimeter of each.

# Q7. Create an abstract class BankAccount with owner and balance.
#     Add abstract method interest() that returns 0.
#     Add a regular method summary() — prints owner, balance, and interest().
#     Create child classes SavingsAccount (interest = 5% of balance) and
#     CurrentAccount (interest = 2% of balance).
#     Each implements only interest(). summary() stays in parent.
#     Store in a list and loop calling summary() on each.

# Q8. Create an abstract class Appliance with brand and abstract method power_usage().
#     Add a regular method bill(hours) in parent — returns power_usage() * hours * 0.08
#     (cost per unit = 0.08).
#     Create child classes AC (power_usage = 2.5), WashingMachine (power_usage = 0.8),
#     Refrigerator (power_usage = 0.15).
#     Each implements only power_usage(). bill() stays in parent.
#     Store in a list, loop through and print brand + bill(30) for each.

# Q9. Create an abstract class Exam with subject and marks.
#     Add abstract method grade() that returns a grade letter.
#     Add a regular method result() in parent — prints subject, marks, and grade().
#     Create child classes TheoryExam (A if >=90, B if >=75, C if >=50, F otherwise) and
#     PracticalExam (A if >=80, B if >=60, F otherwise).
#     Each implements only grade(). result() stays in parent.
#     Store in a list and loop calling result() on each.

# Q10. Create an abstract class Discount with price and abstract method apply().
#      apply() returns the final discounted price.
#      Add a regular method receipt() in parent — prints original price,
#      discount amount (price - apply()), and final price (apply()).
#      Create child classes FlatDiscount (fixed amount off),
#      PercentDiscount (percent off), BuyOneGetOne (50% off).
#      Each implements only apply(). receipt() stays in parent.
#      Store in a list and loop calling receipt() on each.


# Write your answers below:
