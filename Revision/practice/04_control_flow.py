# =============================
# PRACTICE - While Loop (Medium)
# =============================

# Q1. Ask the user to keep entering numbers until they enter 0.
#     Print the total sum and count of numbers entered.

# Q2. Ask the user to enter a number.
#     Keep dividing it by 2 until it becomes less than 1.
#     Print each step.
#     Example: 16 -> 8 -> 4 -> 2 -> 1 -> 0.5 (stop)

# Q3. Print all numbers from 1 to 100 that are divisible by both 3 and 7.

# Q4. Ask the user to enter a password.
#     Give them only 3 attempts.
#     If correct → print "Access granted!"
#     If all 3 attempts fail → print "Account locked!"

# Q5. Keep asking the user to enter a number.
#     Stop when the sum of all entered numbers exceeds 100.
#     Print the final sum.

# Q6. Ask the user to enter numbers one by one.
#     Stop when they enter a negative number.
#     Print the largest number entered.

# Q7. Print all numbers from 1 to 50 that are NOT divisible by 3.

# Q8. Ask the user to enter a word.
#     Keep asking until they enter a word with more than 5 letters.
#     Print "Good word!" when they do.

# Q9. Take a number from the user.
#     Print the sum of all odd numbers from 1 to that number.

# Q10. Keep asking the user to enter a positive number.
#      Print a running average after each entry.
#      Stop when they type 0.

# Write your answers below:



#Q1. Ask the user to keep entering numbers until they enter 0.
#     Print the total sum and count of numbers entered.

number=int(input("Enter the number : "))
sum=0
count=1

while number>0:
    sum+=number
    
    number=int(input("Enter the number : "))
    count+=1
print(sum)
print(count)

# Q2. Ask the user to enter a number.
#     Keep dividing it by 2 until it becomes less than 1.
#     Print each step.
#     Example: 16 -> 8 -> 4 -> 2 -> 1 -> 0.5 (stop)



number1=int(input("enter the number : "))


while number1>=1:
    print(number1)
    number1=number1/2
    
print("stop")  

# Q3. Print all numbers from 1 to 100 that are divisible by both 3 and 7.

i=1
while i<=100:
    if i % 3 ==0 and i % 7 ==0:
        print(i)
    i+=1

# Q4. Ask the user to enter a password.
#     Give them only 3 attempts.
#     If correct → print "Access granted!"
#     If all 3 attempts fail → print "Account locked!"

password="rahul@123"


count=1
while count<=3:
    user_pass=input("enter the password : ")
    if password==user_pass:
     print("Access granted")
    else:
        count+=1
if count>3:
 print("Account locked")


# Q5. Keep asking the user to enter a number.
#     Stop when the sum of all entered numbers exceeds 100.
#     Print the final sum.


sum=0

while sum<=100:
   number2=int(input("enter the number : "))
   sum+=number2
print(sum)


# Q6. Ask the user to enter numbers one by one.
#     Stop when they enter a negative number.
#     Print the largest number entered.

largest=0
number4=int(input("enter the number : "))
while number4>0:
   if number4>largest:
      largest=number4
   number4=int(input("enter the number : "))
print(f"{largest}")


# Print all numbers from 1 to 50 that are NOT divisible by 3

num=1
while num<=50:
   if num % 3 !=0:
      print(num)
   num+=1


# Q9. Take a number from the user.
#     Print the sum of all odd numbers from 1 to that number.


number=int(input("Enter the number : "))

count=1
sum=0

while count<=number:
   if count % 2!=0:
      sum+=count
      count+=1

print(sum)

# Q10. Keep asking the user to enter a positive number.
#      Print a running average after each entry.
#      Stop when they type 0.


   
number=int(input("enter a number : "))

count=0

sum=0

while number!=0:
   
   sum+=number
   count+=1
   avg=sum/count
   number=int(input("enter a number : "))
   
   

print(avg)