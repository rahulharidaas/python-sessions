number=int(input("Enter the number: "))

if number > 0:
    print("The number is postive!")
elif number < 0:
    print("The number is Negative")
else: 
    print("The number is zero !")

x =int(input("Enter the number: "))
for i in range(1,x+1):
    print(i)

guess_number=5;

your_number=int(input("Enter your number : "))
while your_number != guess_number:
    print("wrong try again !")
    your_number=int(input("Enter your number : "))

print("You got it!")


#multiplication table 

y=int(input("Enter the number : "))

for i in range(1,11):
    print(f"{i} * { y }={i*y}")


for  i in range(1, 21):
    if i % 3==0:
        print("fizz")
    elif i % 5==0:
        print("buzz")
    elif i % 3==0 & i % 5==0:
        print ("fizzBuzz")
    else:
        print(i)



