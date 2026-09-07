# =============================
# PRACTICE - Polymorphism
# =============================


# --- EASY (Q1-Q5) ---

# Q1. Create classes Lion, Tiger, Bear — each with roar() method.
#     Lion: "Roarrr!", Tiger: "Grrrr!", Bear: "Growlll!"
#     Store in a list and loop through calling roar() on each.
class Lion:
    def roar(self):
        print ("Lion -Roarrr")
class Bear:
    def roar(self):
        print("Bear - Grrrrr")
class Tiger:
    def roar(self):
        print("tiger-Growlll")

animals=[Lion(),Bear(),Tiger()]

for a in animals:
    a.roar()





# Q2. Create classes Chef, Doctor, Teacher — each with work() method.
#     Each prints what they do. Store in a list and loop calling work() on each.

    

# Q3. Create classes Laptop, Phone, Tablet — each with start() method.
#     Each prints "<device> is starting up". Store in a list and loop calling start().

# Q4. Create classes Rose, Lotus, Sunflower — each with bloom() method.
#     Each prints how it blooms. Store in a list and loop calling bloom() on each.

# Q5. Create classes Rock, Pop, Jazz — each with play() method.
#     Each prints the music style. Store in a list and loop calling play() on each.


# --- MEDIUM (Q6-Q10) ---

# Q6. Create a parent class Vehicle with fuel_type() that prints "Uses fuel".
#     Create child classes Petrol, Diesel, Electric — each overrides fuel_type().
#     Store in a list and loop through calling fuel_type() on each.

# Q7. Create a parent class Shape with area() that returns 0.
#     Create child classes Circle (radius), Rectangle (width, height), Triangle (base, height).
#     Circle area = 3.14 * radius * radius
#     Rectangle area = width * height
#     Triangle area = 0.5 * base * height
#     Store in a list and loop through printing area() of each.

# Q8. Create a parent class Notification with send() that prints "Sending notification".
#     Create child classes SMS, Email, Push — each overrides send() with its own message.
#     Store in a list and loop through calling send() on each.

# Q9. Create a parent class Employee with name and salary.
#     Add bonus() that returns 0.
#     Create child classes Manager (bonus = 20% of salary),
#     Intern (bonus = 5% of salary), Developer (bonus = 15% of salary).
#     Each overrides bonus().
#     Store in a list, loop through and print name + bonus for each.

# Q10. Create a parent class Payment with pay(amount) that prints "Paying <amount>".
#      Create child classes CreditCard, UPI, Cash — each overrides pay().
#      Example: CreditCard: "Paying 500 via Credit Card"
#      Store in a list and loop through calling pay(500) on each.


# --- HARD (Q11-Q15) ---

# Q11. Create a parent class Shape with area() and describe().
#      Create child classes Circle (radius), Rectangle (width, height).
#      Each overrides area() with correct formula.
#      describe() prints: "I am a <shape> with area <area>"  ← calls self.area() inside
#      Store in a list and loop through calling describe() on each.



class Shape:
    def area(self):
        pass
    def describe(self):
        print(f"i am a {type(self).__name__} with {self.area()}")
class Circle(Shape):
    def __init__(self,radius):
         self.radius=radius
    def area(self):
     return 3.14 * self.radius * self.radius
class Rectangle(Shape):
    def __init__(self, width , height):
         self.width=width
         self.height=height
    def area(self):
       
        return self.width * self.height


shapes=[Circle(5), Rectangle(3,4)]
for s in shapes:
    s.describe()
        
# Q12. Create a parent class Appliance with brand.
#      Add status() that prints "<brand>: off".
#      Create child classes WashingMachine (adds load), Microwave (adds power_level).
#      Each overrides status() to include its extra attribute.
#      Store in a list and loop calling status() on each.


class Appliance:
    def __init__(self, brand):
        self.brand=brand
    def status(self):
        print(f"{self.brand}: Off")
class Washingmachine(Appliance):
    def __init__(self, brand , load):
        super().__init__(brand)
        self.load=load
    def status(self):
        print(f"{self.brand} with load of{self.load} :off")

class Microwave(Appliance):
    def __init__(self, brand, power_level):
        super().__init__(brand)
        self.power_level=power_level
    def status(self):
        print(f"{self.brand} with power of {self.power_level}:off")


items=[Washingmachine("sony", "5Kw"), Microwave("Philips", "400w")]
for i in items:
    i.status()
    

# Q13. Create a parent class Sport with name.
#      Add info() that prints "Sport: <name>".
#      Create child classes Cricket (adds players), Football (adds duration).
#      Each overrides info() to include its extra details.
#      Store in a list and loop calling info() on each.

class Sport:
    def __init__(self, name):
        self.name=name
    def info(self):
        print(f"Sport : {self.name}")
class Cricket(Sport):
    def __init__(self,name, players):
        super().__init__(name)
        self.players=players
    def info(self):
        print(f"{self.name} -{self.players}")
class Football(Sport):
    def __init__(self,name, duration):
        super().__init__(name)
        self.duration=duration
    def info(self):
        print(f"{self.name} -{self.duration} mins")

sports=[Cricket("Cricket", 11), Football("Football", 90)]

for s in sports:
    s.info()




# Q14. Create a parent class Account with owner and balance.
#      Add summary() that prints owner and balance.
#      Create child classes SavingsAccount (adds interest_rate) and
#      CurrentAccount (adds overdraft_limit).
#      Each overrides summary() to include its extra detail.
#      Store both in a list and loop calling summary().



class Account:
    def __init__(self, owner , balance):
        self.owner=owner 
        self.balance=balance
    def summary(self):
        print(f"{self.owner}  -{self.balance}")
class SavingsAccount(Account):
    def __init__(self, owner , balance , int_rate):
        super().__init__(owner , balance)
        self.int_rate=int_rate
    def summary(self):
        print(f"{self.owner}  -{self.balance} with interest rate {self.int_rate}")
class CurrentAccount(Account):
    def __init__(self, owner, balance, overdraft):
        super().__init__(owner, balance)
        self.overdraft=overdraft
    def summary(self):
        print(f"{self.owner}  -{self.balance} with overdraft {self.overdraft}")

accounts=[SavingsAccount("rahul", 50000,6), CurrentAccount("ram", 4000, 1000)]
for a in accounts:
    a.summary()
       


# Q15. Create a parent class Discount with price.
#      Add apply_discount() that returns price unchanged.
#      Create child classes SeasonalDiscount (10% off),
#      MemberDiscount (20% off), ClearanceDiscount (50% off).
#      Each overrides apply_discount() with correct calculation.
#      Store in a list, loop through and print original price and discounted price.

class Discount:
    def __init__(self,price):
        self.price=price
    def apply_discount(self):
        return self.price
class SeasonalDiscount(Discount):
    def apply_discount(self):
        return self.price * 0.10

class MemberDiscount(Discount):
    def apply_discount(self):
            return self.price * 0.20


class  ClearanceDiscount(Discount):
      def apply_discount(self):
                 return self.price * 0.50


disc=[SeasonalDiscount(1000),MemberDiscount(1000), ClearanceDiscount(1000)]
for d in disc:
     print(f"price is {d.price}-{d.apply_discount()}")


# =============================
# MORE PRACTICE - Polymorphism
# =============================

# --- MEDIUM (Q16-Q20) ---

# Q16. Create a parent class Animal with name and sound.
#      Add speak() that prints "<name> says <sound>".
#      Create child classes Dog, Cat, Parrot — each passes its own sound in __init__.
#      Dog: "Woof", Cat: "Meow", Parrot: "Hello!"
#      Store in a list and loop calling speak() on each.
#      (No need to override speak() — just pass the right sound)

# Q17. Create a parent class Bank with name and interest_rate.
#      Add info() that prints bank name and interest rate.
#      Create child classes SBI, HDFC, ICICI — each overrides info()
#      to add its own tagline after the basic info.
#      Store in a list and loop calling info() on each.



class Bank:
    def __init__(self, name , interest_rate):
        self.name=name
        self.interest_rate=interest_rate
    def info(self):
        print(f"{self.name } - {self.interest_rate}")

class SBI(Bank):
    def __init__(self, name , interest_rate):
        self.name=name
        self.interest_rate=interest_rate
    def info(self):
        print(f"{self.name } - {self.interest_rate} | India's Largest Bank ")
class ICICI(Bank):
    def __init__(self, name , interest_rate):
            self.name=name
            self.interest_rate=interest_rate
    def info(self):
            print(f"{self.name } - {self.interest_rate} | We understand your world")


banks=[SBI("SBI", 7), ICICI("ICICI", 8)]
for bank in banks:
    bank.info()



# Q18. Create a parent class Transport with speed.
#      Add describe() that prints "Speed: <speed> km/h".
#      Create child classes Train, Plane, Ship — each overrides describe()
#      to include its own mode of travel message + speed.
#      Store in a list and loop calling describe() on each.



# Q19. Create a parent class Exam with subject and marks.
#      Add result() that prints "Pass" if marks >= 50, else "Fail".
#      Create child classes TheoryExam and PracticalExam.
#      TheoryExam overrides result() — pass if marks >= 40.
#      PracticalExam overrides result() — pass if marks >= 60.
#      Store in a list and loop calling result() on each.

# Q20. Create a parent class Message with sender and text.
#      Add send() that prints "<sender>: <text>".
#      Create child classes WhatsApp, Email, SMS — each overrides send()
#      to include the platform name.
#      Example: WhatsApp → "[WhatsApp] Rahul: Hello!"
#      Store in a list and loop calling send() on each.


# --- HARD (Q21-Q30) ---

# Q21. Create a parent class Vehicle with brand and speed.
#      Add move() that prints "<brand> is moving".
#      Add fuel_cost(km) that returns 0.
#      Create child classes Car (fuel_cost = km * 5),
#      Bike (fuel_cost = km * 2), Truck (fuel_cost = km * 10).
#      Each overrides fuel_cost().
#      Store in a list, loop through and print brand + fuel cost for 100 km.


class Vehicle:
    def __init__(self, brand , speed):
        self.brand=brand 
        self.speed=speed
    def move(self):
        print(f"{self.brand} is moving")
    def fuel_cost(self):
        return 0 
class Car(Vehicle):
    
    def fuel_cost(self, km):
        return km * 5

class Bike(Vehicle):
    def fuel_cost(self, km):
        return km * 2
class Truck(Vehicle):
    def fuel_cost(self, km):
        return km * 10

vehicles=[Car("Toyota",10), Bike("Honda",10), Truck("TATA" ,10)]
for v in vehicles:
    print (f"{v.brand}-{v.fuel_cost(10)}")


# Q22. Create a parent class Employee with name and salary.
#      Add tax() that returns 0.
#      Add net_salary() that returns salary - tax() — defined in parent only.
#      Create child classes Manager (tax = 30% of salary),
#      Developer (tax = 20% of salary), Intern (tax = 5% of salary).
#      Each overrides only tax().
#      Store in a list, loop through and print name + net_salary().

class Employee:
    def __init__(self, name , salary):
        self.name=name
        self.salary=salary
    def tax(self):
        return 0 
    def net_salary(self):
        return self.salary-self.tax()
class Manager(Employee):
    def tax(self):
        return self.salary * .30
class Developer(Employee):
    def tax(self,):
        return self.salary *.20
class Intern(Employee):
    def tax(self):
        return self.salary  * .05

users=[Manager("Rahul", 100000), Developer("Meena", 50000), Intern("ram",30000)]

for user in users:
    print(f"{user.name}-{user.net_salary()}")

# Q23. Create a parent class Food with name and price.
#      Add calories() that returns 0.
#      Add display() that prints name, price, and calories — defined in parent.
#      Create child classes Pizza (calories = 300), Burger (calories = 250),
#      Salad (calories = 80). Each overrides only calories().
#      Store in a list and loop calling display() on each.

class Food:
    def __init__(self, name , price):
        self.name=name
        self.price=price
    def calories(self):
        return 0
    def display(self):
        print(f"{self. name}  - {self.price} - {self.calories()}")
class Pizza(Food):
    def calories(self):
        return 300
class Burger(Food):
    def calories(self):
        return 250

items=[Pizza("Dominos", 2000), Burger("KFC", 300)]
for item in items:
    item.display()




# Q24. Create a parent class Subscription with plan and price.
#      Add features() that returns an empty list.
#      Add display() that prints plan, price, and features() — defined in parent.
#      Create child classes Basic (features: ["Stream", "1 screen"]),
#      Standard (features: ["Stream", "2 screens", "HD"]),
#      Premium (features: ["Stream", "4 screens", "4K", "Downloads"]).
#      Each overrides features() to return its list.
#      Store in a list and loop calling display() on each.

class Subscription:
    def __init__(self, plan , price):
        self.plan=plan
        self.price=price
    def features(self):
        return []
    def display(self):
        print(f"{self.plan}-{self.price}-{self.features()}")
class Basic(Subscription):
    def features(self):
        return ["stream", "1 screen"]
class Standard(Subscription):
    def features(self):
        return ["stream","2 screens", "HD"]
class Premium(Subscription):
    def features(self):
        return ["Stream", "4 screens", "4K", "Downloads"]


items=[Basic("Basic", 100), Standard("standard", 200), Premium("Prem", 300)]
for item in items:
    item.display()




# Q25. Create a parent class Game with title.
#      Add start() that prints "Starting <title>".
#      Add score(level) that returns 0.
#      Create child classes ActionGame (score = level * 100),
#      PuzzleGame (score = level * 50), RacingGame (score = level * 75).
#      Each overrides score().
#      Store in a list, loop through and print title + score(5) for each.


class Game:
    def __init__(self, title):
        self.title=title
    def start(self):
            print(self.title)
    def score(self,level):
        return 0
class ActionGame(Game):
    def score(self, level):
        return level * 100
class PuzzleGame(Game):
    def score(self, level):
        return level * 50
class RacingGame(Game):
    def score(self, level):
        return level * 75



games=[ActionGame("Kiing kong"), PuzzleGame("Puzzle"), RacingGame("racecar")]
for game in games:
    print(f"{game.title}-{game.score(5)}")





# Q26. Create a parent class Shape with color.
#      Add area() that returns 0.
#      Add describe() — defined in parent — that prints:
#      "A <color> <shape_name> with area <area>"  (use type(self).__name__)
#      Create child classes Circle (radius), Square (side), Triangle (base, height).
#      Each overrides area() only. describe() stays in parent.
#      Store in a list and loop calling describe() on each.

# Q27. Create a parent class Loan with owner, amount, years.
#      Add interest() that returns 0.
#      Add summary() — defined in parent — that prints owner, amount, and interest().
#      Create child classes HomeLoan (interest = amount * 0.07 * years),
#      CarLoan (interest = amount * 0.09 * years),
#      PersonalLoan (interest = amount * 0.12 * years).
#      Each overrides interest() only.
#      Store in a list and loop calling summary() on each.

# Q28. Create a parent class Delivery with item and distance.
#      Add cost() that returns 0.
#      Add receipt() — defined in parent — that prints item, distance, and cost().
#      Create child classes BikeDelivery (cost = distance * 5),
#      VanDelivery (cost = distance * 10), DroneDelivery (cost = distance * 20).
#      Each overrides cost() only.
#      Store in a list and loop calling receipt() on each.

# Q29. Create a parent class Athlete with name and sport.
#      Add performance() that prints "<name> is competing in <sport>".
#      Add prize(rank) that returns 0.
#      Create child classes GoldAthlete (rank 1 → prize = 100000),
#      SilverAthlete (rank 2 → prize = 50000), BronzeAthlete (rank 3 → prize = 25000).
#      Each overrides prize().
#      Store in a list, loop through and print name + prize(rank).

# Q30. Create a parent class Report with title and data (list of numbers).
#      Add summary() that prints title.
#      Add analyse() that returns 0 — child classes override this.
#      Create child classes SumReport (analyse = sum of data),
#      AverageReport (analyse = average of data),
#      MaxReport (analyse = max of data).
#      summary() — defined in parent — prints title + analyse() result.
#      Store in a list and loop calling summary() on each.


# --- HARD (Q31-Q35) ---

# Q31. Create a parent class Printer with brand.
#      Add print_speed() that returns 0 (pages per minute).
#      Add summary() in parent that prints: "<brand> prints <print_speed()> pages/min"
#      Create child classes InkjetPrinter (print_speed = 10),
#      LaserPrinter (print_speed = 30), DotMatrixPrinter (print_speed = 5).
#      Each overrides only print_speed(). summary() stays in parent.
#      Store in a list and loop calling summary() on each.

# Q32. Create a parent class Warehouse with location and capacity.
#      Add occupancy() that returns 0 (percentage used).
#      Add status() in parent: prints location + "at <occupancy()>% capacity".
#      Create child classes FoodWarehouse (occupancy = 85),
#      ElectronicsWarehouse (occupancy = 60), ClothingWarehouse (occupancy = 40).
#      Each overrides only occupancy(). status() stays in parent.
#      Store in a list and loop calling status() on each.

# Q33. Create a parent class Ticket with event and price.
#      Add service_fee() that returns 0.
#      Add total() in parent that returns price + service_fee().
#      Add receipt() in parent that prints event, price, service_fee(), and total().
#      Create child classes ConcertTicket (fee = 10% of price),
#      SportsTicket (fee = 5% of price), MovieTicket (fee = 2% of price).
#      Each overrides only service_fee(). receipt() and total() stay in parent.
#      Store in a list and loop calling receipt() on each.

# Q34. Create a parent class Robot with name and battery (%).
#      Add task() that returns "No task".
#      Add power_usage() that returns 0.
#      Add report() in parent that prints:
#      "<name> | Task: <task()> | Power used: <power_usage()>% | Battery left: <battery - power_usage()>%"
#      Create child classes CleaningRobot (task="Cleaning", power_usage=20),
#      CookingRobot (task="Cooking", power_usage=35),
#      SecurityRobot (task="Patrolling", power_usage=15).
#      Each overrides task() and power_usage(). report() stays in parent.
#      Store in a list and loop calling report() on each.

# Q35. Create a parent class Investor with name and amount.
#      Add returns(years) that returns 0.
#      Add summary(years) in parent that prints:
#      "<name> invested <amount>, gets back <returns(years)> after <years> years"
#      Create child classes StockInvestor (returns = amount * 1.12 ** years),
#      FDInvestor (returns = amount * 1.07 ** years),
#      GoldInvestor (returns = amount * 1.05 ** years).
#      Each overrides only returns(years). summary() stays in parent.
#      Store in a list and loop calling summary(10) on each.


# Write your answers below: