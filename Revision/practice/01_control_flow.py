name="rahul"
age=37
height=6.1
is_student = True

print(name, age, height , is_student)
print (type(name))
print (type(age))
print (type(height))
print (type(is_student))


#-- multiple assignments----

x=y=z=10
print(x, y , z)

#-- Arithmetic operations 

a=10
b=3

print(a + b)
print(a - b)
print(a / b)
print(a // b)
print(a * b)
print(a ** b)



# comparison operators 

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)


# Assignment operators 

n = 10
n += 5
n -= 3
n *= 2
n /= 4
n //= 2
n **= 3
print(n)


# if/elif/else


age=int(input("Enter your age : "))
if age >=18:
    print("You are eligible")
else:
    print("You are not eligible")



marks=int(input("Enter your marks : "))

if marks >=90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >=60:
    print("Grade C")
else:
    print("Grade D")
    
# Nested if 
# if inside another if 

dob=int(input("Enter your age : "))
has_id=bool(input("Do you have ID (True/False): "))
if dob >=18:
    if has_id == True:
        print("You are eligible to vote")
    else:
        print("You are not eligible")
else:
    print("You are too Young")

#-- For loop---

for i in range(5):
    print(i)


