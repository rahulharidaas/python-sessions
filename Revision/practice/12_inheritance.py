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


class BankAccount:
    def __init__(self, owner , balance):
        self.owner=owner 
        self.balance=balance


    def deposit(self, amount):
        self.balance+=amount
    def get_balance(self):
        print(self.balance)
class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        self.owner=owner 
        self.balance=balance
        self.interest_rate=interest_rate
    def add_interest(self):
        interest=self.interest_rate * self.balance /100
        self.balance+=interest
        return self.balance

s1 = SavingsAccount("rahul", 10000,5)
s1.deposit(2000)
s1.get_balance()      
s1.add_interest()
s1.get_balance()       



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



class Employee:
    def __init__(self,name, salary):
        self.name=name
        self.salary=salary
    def display(self):
        print(f"{self.name} -{self.salary}")
class Manager(Employee):
    def __init__(self, name, salary , department):
        self.name=name
        self.salary=salary
        self.department=department
    def display(self):
        print(f"{self.name}- {self.salary} -{self.department}")
class Intern(Employee):
    def __init__(self, name , salary , duration):
        self.name=name
        self.salary=salary
        self.duration=duration
    def display(self):
        print(f"{self.name} - {self.salary}-{self.duration} Months ")

e = Employee("Rahul", 50000)
m = Manager("Alice", 80000, "IT")
i = Intern("Bob", 15000, 6)

e.display()
m.display()
i.display()



# --- HARD (Q11-Q15) ---

# Q11. Create a parent class LibraryItem with title and author.
#      Add a method info() that prints title and author.
#      Create child classes Book and Magazine.
#      Book adds pages attribute and overrides info() to include pages.
#      Magazine adds issue_number and overrides info() to include it.
#      Create objects and test all.


class LibraryItem:

    def __init__(self, title , author):
        self.title=title 
        self.author=author
    def info(self):
        print(f"{self.title} -{self.author }")

class Book(LibraryItem):
    def __init__(self, title, author, pages):
        self.title=title
        self.author=author
        self.pages=pages 
    def info(self):
        print(f"{self.title}-{self.author}-{self.pages}")
class Magazine(LibraryItem):
    def __init__(self, title, author, issue_number):
            self.title=title
            self.author=author
            self.issue_number=issue_number
    def info(self):
        print(f"{self.title}-{self.author}-{self.issue_number}")


l=LibraryItem("odyssey", "nolan")
l.info()

b=Book("Morning Saga", "Loiuse", 40)
b.info()


    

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


class Account:
    def __init__(self, owner, balance):
        self.owner=owner
        self.balance=balance 
class SavingsAccount(Account):
    def __init__(self, owner, balance, minimum_balance):
        self.owner=owner
        self.balance=balance
        self.minimum_balance=minimum_balance
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insuffficient Balance")
        elif self.balance-amount<self.minimum_balance:
            print("Cannot go below minimum balance!")
        else:
            self.balance-=amount

            
class CurrentAccount(Account):

    def __init__(self, owner, balance,overdraft ):
        self.owner=owner
        self.balance=balance
        self.overdraft=overdraft
    def withdraw(self, amount):
        if self.balance-amount < -self.overdraft:
            print("Overdraft limit exceeded")
        else:
            self.balance-=amount


# Q15. Create a parent class Staff with name, department, salary.
#      Create child classes Teacher and Principal.
#      Teacher adds subject and overrides display() to include subject.
#      Principal adds years_of_experience and overrides display() to include it.
#      Add a method give_raise(percent) in parent — both child classes inherit it.
#      Create objects, give raises, and display updated details.

class Staff:
    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):
        print(f"{self.name} - {self.department} - {self.salary}")

    def give_raise(self, percent):
        amount = self.salary * percent / 100
        self.salary += amount


class Teacher(Staff):
    def __init__(self, name, department, salary, subject):
        self.name = name
        self.department = department
        self.salary = salary
        self.subject = subject

    def display(self):
        print(f"{self.name} - {self.department} - {self.salary} - {self.subject}")


class Principal(Staff):
    def __init__(self, name, department, salary, years_of_exp):
        self.name = name
        self.department = department
        self.salary = salary
        self.years_of_exp = years_of_exp

    def display(self):
        print(f"{self.name} - {self.department} - {self.salary} - {self.years_of_exp} years")


t = Teacher("Rahul", "Science", 50000, "Physics")
t.display()
t.give_raise(10)
t.display()

p = Principal("Alice", "Admin", 90000, 15)
p.display()
p.give_raise(5)
p.display()




# =============================
# PRACTICE - super()
# =============================

# --- MEDIUM ---

# Q16. Create a parent class Person with name and age.
#      Create a child class Student using super() to pass name and age.
#      Student adds grade attribute.
#      Add display() that prints name, age and grade.


class Person:
    def __init__(self, name, age):
        self.name=name 
        self.age=age
    def display(self):
        print(f"{self.name}-{self.age}")
class Student(Person):
    def __init__(self, name , age, grade):
     super().__init__(name , age )
     self.grade=grade
    def display(self):
       print(f"{self.name}-{self.age}-{self.grade}")


s1 = Student("Rahul", 25, "A")
s1.display()

# Q17. Create a parent class Vehicle with brand and speed.
#      Create a child class Car using super() — adds color attribute.
#      Add display() that prints brand, speed and color.

class Vehicle:
    def __init__(self, brand , speed):
        self.brand=brand
        self.speed=speed
    def display(self):
        print(f"{self.brand}-{self.speed}")
class Car(Vehicle):
    def __init__(self, brand , speed , color):
        super().__init__(brand , speed)
        self.color=color
    def display(self):
        print(f"{self.brand}-{self.speed}-{self.color}")


c=Car("honda", 120, "blue")
c.display()


# Q18. Create a parent class Animal with name.
#      Add speak() that prints "<name> makes a sound".
#      Create child class Dog using super() — adds breed attribute.
#      Dog overrides speak(): first calls super().speak(), then prints
#      "<name> is a <breed> and says Woof!"

class Animal:
    def __init__(self,name):
        self.name=name
    def speak(self):
        print(f"{self.name} makes as sound")
class Dog(Animal):
    def __init__(self,name , breed):
        super().__init__(name)
        self.breed=breed
    def speak(self):
        super().speak()
        print(f"{self.name} is a {self.breed} says woof!")

d = Dog("Bruno", "Labrador")
d.speak()

# Q19. Create a parent class BankAccount with owner and balance.
#      Add deposit() and display() methods.
#      Create child class SavingsAccount using super() — adds interest_rate.
#      Add add_interest() that increases balance by interest_rate percent.
#      Call display() before and after adding interest.

class BankAccount:
    def __init__(self, owner , balance):
        self.owner=owner 
        self.balance=balance
    def deposit(self, amount):
        self.balance+=amount
    def display(self):
        print(f"{self.owner}-{self.balance}")
class SavingsAccount(BankAccount):
    def __init__(self, owner, balance , interest_rate):
        super().__init__(owner, balance)
        self.interest_rate=interest_rate
    
    def add_interest_rate(self):
        interest=self.balance *  self.interest_rate/100
        self.balance+=interest
    

s=SavingsAccount("rahul", 10000, 5)
s.deposit(10000)
s.display()
s.add_interest_rate()
s.display()

# --- HARD ---

# Q20. Create a parent class Employee with name, department, salary.
#      Add display() that prints all three.
#      Create child classes Manager and Intern — both use super().
#      Manager adds team_size — overrides display() by calling super().display()
#      then prints "Manages a team of <team_size>".
#      Intern adds duration — overrides display() by calling super().display()
#      then prints "Internship duration: <duration> months".
#      Create objects of both and call display().

class Employee:
    def __init__(self , name , department , salary):
        self.name= name
        self.department=department 
        self.salary=salary
    def display(self):
        print(f"{self.name}- {self.department} -{self.salary}")
class Manager(Employee):
    def __init__(self, name , department , salary, team_size):
        super().__init__( name, department , salary )
        self.team_size=team_size
    def display(self):
        super().display()
        print(f"Manages a team of {self.team_size}") 

class Intern(Employee):
    def __init__(self, name , department , salary, duration):
        super().__init__( name, department , salary )
        self.duration=duration
    def display(self):
            super().display()
            print(f"internship duration {self.duration}")

m = Manager("Alice", "IT", 80000, 5)
i = Intern("Bob", "HR", 15000, 6)

m.display()
i.display()

# Q21. Create a parent class Shape with color.
#      Add describe() that prints "A <color> shape".
#      Create child classes Circle and Rectangle — both use super().
#      Circle adds radius — overrides describe() by calling super().describe()
#      then prints area.
#      Rectangle adds width and height — overrides describe() similarly.
#      Create objects and call describe() on each.

# Q22. Create a parent class LibraryItem with title, author, year.
#      Add info() that prints all three.
#      Create child classes Book and Magazine — both use super().
#      Book adds pages — overrides info() calling super().info() then prints pages.
#      Magazine adds issue — overrides info() calling super().info() then prints issue.
#      Store both in a list and call info() on each.

# Write your answers below:
