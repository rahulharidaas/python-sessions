
# =============================
# HARDER PRACTICE - Control Flow
# =============================

# Q6. Print the following pattern using loops:
#     *
#     * *
#     * * *
#     * * * *
#     * * * * *

# Q7. Ask the user to enter a number.
#     Check if it is a PRIME number or not.
#     (A prime number is only divisible by 1 and itself. e.g. 2, 3, 5, 7, 11)

# Q8. Print the Fibonacci sequence up to N terms.
#     Ask the user for N.
#     Fibonacci: 0, 1, 1, 2, 3, 5, 8, 13, 21 ...
#     (each number is the sum of the previous two)

# Q9. Ask the user to enter a number.
#     Print the sum of all digits in that number.
#     Example: 1234 -> 1 + 2 + 3 + 4 = 10

# Q10. Ask the user to enter a number.
#      Reverse the digits of that number using a loop (no slicing).
#      Example: 1234 -> 4321

# Write your answers below:


# Q6 
for i in range(1, 6):
        for j in range(i):
         print("*" , end=" ")
        print()

#---------------------------

for i in range(5, 0 , -1):
     for j in range(i):
          print("*", end=" ")
     print()

for i in range(1, 6):
     for j in range(i):
          print(j+1, end=" ")
     print()
     
# Q7 
number=int(input("Enter the number : "))
is_prime=True

for i in range(2 , number):
     if number % i==0 :
          is_prime=False
          break
     
if is_prime:
     print(f"{number} is a prime number")
else: 
     print(f"{number} is not a prime")
    

#Q9

a=int(input("enter the  number : "))
sum=0
while a>0:
     digit=a % 10
     sum+=digit
     a//=10
print(sum)

b=int(input("Enter the number : "))
rev=0
while b>0: 
     digit=b % 10
     rev =rev * 10 + digit
     b//=10


print(f"reversed Number is {rev}")

#      Print all EVEN numbers from 1 to N using a while loop.
number=int(input("enter a number : "))
for i in range(1,number+1):
    while i % 2==0:
        print(i)
        break


