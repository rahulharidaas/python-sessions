
# Q11. Take a tuple of numbers (1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
#      Print the sum of even numbers using a for loop.
numbers=(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
sum=0
for num in numbers:
    if num % 2==0:
        sum+=num
print(sum)

# Q12. Create a tuple of (name, mark) pairs.
#      Example: (("Rahul", 85), ("Alice", 92), ("Bob", 78))
#      Print each student name and mark.
#      Print the name of the student with highest mark.

students=(("Rahul", 85), ("Alice", 92), ("Bob", 78))

for name, mark in students:
    print(f"{name} - {mark}")


topper=""
high=0

for name, mark in students:
    if mark > high:
        high=mark
        topper=name
print(f"Top student is {topper} with {high} marks")

# Q13. Take a tuple of words ("apple", "banana", "kiwi", "mango").
#      Create a new tuple with only words longer than 4 letters.
#      (convert to list, filter, convert back to tuple)

words=("apple", "banana", "kiwi", "mango")

new_list=[]

for  word in words:
    if len(word)>4:
        new_list.append(word)
new_list1=tuple(new_list)
print (new_list1)

# Q14. Take a tuple of numbers (5, 3, 8, 1, 9, 2, 7).
#      Without using min() or max(),
numbers=(5, 3, 8, 1, 9, 2, 7)

largest=numbers[0]
smallest=numbers[0]
for  num in numbers:
    if num>largest:
        largest=num
    if num<smallest:
        smallest=num
print(largest)
print(smallest)


# Q15. Take a tuple of (name, age) pairs.
#      Example: (("Rahul", 25), ("Alice", 17), ("Bob", 30), ("Charlie", 15))
#      Print only names of people who are 18 or above.

students=(("Rahul", 25), ("Alice", 17), ("Bob", 30), ("Charlie", 15))

for name, age  in students:
    if age>20:
        print(f'{name} - {age}')


# Q16. Take a tuple of numbers (1, 2, 3, 4, 5).
#      Create a new tuple with each number doubled.
#      (convert to list, double, convert back to tuple)

# Q17. Take a tuple of names ("Rahul", "Alice", "Bob", "Charlie", "Eve").
#      Print names in reverse order using a for loop.

# Q18. Take two tuples (1, 2, 3) and (4, 5, 6).
#      Merge them and print the sum of all numbers.

# Q19. Take a tuple of temperatures (32, 45, 28, 55, 40, 22, 38).
#      Print how many are above average temperature.

# Q20. Take a tuple of (product, price) pairs.
#      Example: (("Apple", 50), ("Banana", 20), ("Mango", 80))
#      Print all products, total cost if you buy all,
#      and the most expensive product.


# Q21. Take a tuple of numbers (1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
#      Print the numbers in reverse order without using slicing.

# Q22. Take a tuple of words ("apple", "banana", "kiwi", "mango", "fig").
#      Print the words in alphabetical order.
#      (convert to list, sort, print)

words=("apple", "banana", "kiwi", "mango", "fig")

new_words=list(words)

new_words.sort()
print(new_words)

# Q23. Take a tuple of numbers (3, 7, 2, 9, 4, 6, 1, 8).
#      Print the second smallest number.


numbers = (3, 7, 2, 9, 4, 6, 1, 8)


smallest=numbers[0]

for num in numbers:
    if num<smallest:
        smallest=num

second_smallest=None

for num in numbers:
    if num !=smallest:
        if second_smallest is None or num < smallest:
            second_smallest=num
print(f'Second smallest number is {second_smallest}')

# Q24. Take a tuple of (name, age, city) for 3 students.
#      Print only students who are from "Hyderabad".
students = (("Rahul", 25, "Hyderabad"), ("Alice", 22, "Mumbai"), ("Bob", 30, "Hyderabad"))

for name , age, city in students:
    if city=="Hyderabad":
        print(f"{name}-{age}-{city}")

# Q25. Take a tuple of numbers (1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
#      Split into two tuples — one for even, one for odd numbers.
#      (use loop and convert back to tuple)

numbers =(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
new_numbers=list(numbers)

even=[]
odd=[]


for num in numbers:
    if num % 2==0:
        even.append(num)
    else:
        odd.append(num)
print(even)
print(odd)


