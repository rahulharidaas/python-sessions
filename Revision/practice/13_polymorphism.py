# =============================
# PRACTICE - Polymorphism
# =============================


# --- EASY (Q1-Q5) ---

# Q1. Create classes Lion, Tiger, Bear — each with roar() method.
#     Lion: "Roarrr!", Tiger: "Grrrr!", Bear: "Growlll!"
#     Store in a list and loop through calling roar() on each.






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

# Q12. Create a parent class Appliance with brand.
#      Add status() that prints "<brand>: off".
#      Create child classes WashingMachine (adds load), Microwave (adds power_level).
#      Each overrides status() to include its extra attribute.
#      Store in a list and loop calling status() on each.

# Q13. Create a parent class Sport with name.
#      Add info() that prints "Sport: <name>".
#      Create child classes Cricket (adds players), Football (adds duration).
#      Each overrides info() to include its extra details.
#      Store in a list and loop calling info() on each.

# Q14. Create a parent class Account with owner and balance.
#      Add summary() that prints owner and balance.
#      Create child classes SavingsAccount (adds interest_rate) and
#      CurrentAccount (adds overdraft_limit).
#      Each overrides summary() to include its extra detail.
#      Store both in a list and loop calling summary().

# Q15. Create a parent class Discount with price.
#      Add apply_discount() that returns price unchanged.
#      Create child classes SeasonalDiscount (10% off),
#      MemberDiscount (20% off), ClearanceDiscount (50% off).
#      Each overrides apply_discount() with correct calculation.
#      Store in a list, loop through and print original price and discounted price.


# Write your answers below:
