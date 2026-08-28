# =============================
# PRACTICE - Inheritance & Method Overriding
# =============================


# --- EASY (Q1-Q5) ---

# Q1. Create a parent class Animal with name and a method speak() that prints
#     "Animal makes a sound". Create a child class Dog that inherits from Animal
#     and adds a method fetch() that prints "Bruno is fetching the ball!".
#     Create a Dog object and call both speak() and fetch().

# Q2. Create a parent class Vehicle with brand and speed.
#     Add a method info() that prints brand and speed.
#     Create a child class Bike that inherits from Vehicle.
#     Add a method wheelie() that prints "Doing a wheelie!".
#     Create a Bike object and call info() and wheelie().

# Q3. Create a parent class Person with name and age.
#     Add a method greet() that prints "Hi I am <name>".
#     Create a child class Employee that inherits from Person
#     and adds a method work() that prints "<name> is working".
#     Create an Employee object and call both methods.

# Q4. Create a parent class Shape with a method draw() that prints "Drawing a shape".
#     Create child classes Triangle, Circle, Square — each overrides draw()
#     with their own message.
#     Create one object of each and call draw().

# Q5. Create a parent class Appliance with brand.
#     Add a method turn_on() that prints "<brand> is on".
#     Create child classes WashingMachine and Refrigerator.
#     Each adds its own method (wash() and cool() respectively).
#     Create objects and call all methods.


# --- MEDIUM (Q6-Q10) ---

# Q6. Create a parent class Animal with name.
#     Add a method speak() that prints "Animal makes a sound".
#     Create child classes Dog, Cat, Cow — each overrides speak().
#     Store all three in a list and loop through calling speak() on each.

# Q7. Create a parent class Person with name and age.
#     Create a child class Student that adds grade attribute in its own __init__.
#     Add a method display() that prints name, age and grade.
#     Create 2 Student objects and call display() on each.

# Q8. Create a parent class BankAccount with owner and balance.
#     Add methods deposit() and get_balance().
#     Create a child class SavingsAccount that inherits from BankAccount
#     and adds interest_rate attribute in its own __init__.
#     Add a method add_interest() that increases balance by interest_rate percent.
#     Create a SavingsAccount and test all methods.

# Q9. Create a parent class Vehicle with brand and speed.
#     Add a method move() that prints "<brand> is moving at <speed> km/h".
#     Create child classes Car and Truck.
#     Car overrides move() with "Car is driving at <speed> km/h".
#     Truck overrides move() with "Truck is hauling at <speed> km/h".
#     Create objects and call move() on all three.

# Q10. Create a parent class Employee with name and salary.
#      Add a method display() that prints name and salary.
#      Create child classes Manager and Intern.
#      Manager adds department attribute and overrides display() to include it.
#      Intern adds duration attribute and overrides display() to include it.
#      Create objects of each and call display().


# --- HARD (Q11-Q15) ---

# Q11. Create a parent class LibraryItem with title and author.
#      Add a method info() that prints title and author.
#      Create child classes Book and Magazine.
#      Book adds pages attribute and overrides info() to include pages.
#      Magazine adds issue_number and overrides info() to include it.
#      Create objects and test all.

# Q12. Create a parent class Animal with name and sound.
#      Add a method speak() that prints "<name> says <sound>".
#      Create child classes Dog, Cat, Cow — each passes its own sound
#      in its own __init__ (no need to override speak()).
#      Example: Dog("Bruno") → Bruno says Woof!

# Q13. Create a parent class Product with name and price.
#      Add methods get_price() and display().
#      Create child classes PhysicalProduct and DigitalProduct.
#      PhysicalProduct adds weight and overrides display() to include weight.
#      DigitalProduct adds file_size and overrides display() to include file_size.
#      Create a list of mixed products and call display() on each.

# Q14. Create a parent class Account with owner and balance.
#      Create child classes CurrentAccount and SavingsAccount.
#      CurrentAccount adds overdraft_limit — withdraw() allows going negative
#      up to the overdraft_limit.
#      SavingsAccount adds min_balance — withdraw() stops if balance would
#      go below min_balance.
#      Test both with various withdrawal amounts.

# Q15. Create a parent class Staff with name, department, salary.
#      Create child classes Teacher and Principal.
#      Teacher adds subject and overrides display() to include subject.
#      Principal adds years_of_experience and overrides display() to include it.
#      Add a method give_raise(percent) in parent — both child classes inherit it.
#      Create objects, give raises, and display updated details.

# Write your answers below:
