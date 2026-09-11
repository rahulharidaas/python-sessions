# =============================
# PRACTICE - Abstract Classes
# =============================

from abc import ABC, abstractmethod


# --- EASY (Q1-Q5) ---

# Q1. Create an abstract class Shape with abstract method area().
#     Create child classes Circle (radius) and Rectangle (width, height).
#     Each implements area() with correct formula.
#     Create objects and print area of each.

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


# Write your answers below:
