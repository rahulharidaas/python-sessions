# Q1. Write a function remove_duplicates(lst) that takes a list and returns a new list with duplicates removed, keeping the original order.


# remove_duplicates([1, 2, 2, 3, 3, 3, 4])  → [1, 2, 3, 4]




def remove_duplicates(numbers):
       lst=[]
       for num in numbers:
              if num not in lst:
                     lst.append(num)
       return lst

result=remove_duplicates([1, 2, 2, 3, 3, 3, 4])
print(result)



# Q2. Write a function calculator(a, b, operator) that performs +, -, *, / based on the operator passed.


# calculator(10, 5, "+")  → 15
# calculator(10, 5, "/")  → 2.0



def calculator(a,b , operator):
       if operator =="+":
           return a+b
       elif operator == "-":
             return a-b
       elif operator=="*":
             return a * b
       else :
             return a/b

result=calculator(4,5,"*")  
print(result)


# Q3. Write a function word_count(sentence) that returns a dictionary with each word and how many times it appears.


# word_count("hi hello hi bye")  → {"hi": 2, "hello": 1, "bye": 1}

def word_count(sentence):
      count={}
      words=sentence.split()
      for word in words:
            if word in count:
                  count[word]=count.get(word,0)+1
            else:
                  count[word]=1
      return count

result=word_count("hi hello hi bye ")
print(result)

# Q1. Write a function second_largest(numbers) that returns the second largest number in a list without using sort().

def second_largest(numbers):
      largest=None
      sec_largest=None

      for num in numbers:
            if largest is None or num>largest:
                  sec_largest=largest
                  largest=num
            elif sec_largest is None or (num > sec_largest and num!=largest):
                  sec_largest=num
      return sec_largest
result=second_largest([3, 1, 4, 1, 5, 9, 2, 6])
print(result)

# Q2. Write a function is_prime(n) that returns True if a number is prime, False otherwise. Then print all prime numbers from 1 to 50.

def is_prime(n):
      if n < 2:
            return False
      for i  in range(2, n):
            if n % i==0:
                  return False
      return True


result=is_prime(7)
print(result)

# Q4. Write a function group_by_grade(students) that takes a dictionary of names and marks, and returns a new dictionary grouping them by grade A, B, C, Fail.

def group_by_grade(students):
     result = {"A": [], "B": [], "C": [], "Fail": []}
     for key, value in students.items():
            if value >= 90:
                  result["A"].append(key)
            elif value>=75:
                  result["B"].append(key)
            elif value >=50:
                  result["C"].append(key)
            else:
                  result["Fail"].append(key)
     return result
            
result=group_by_grade(students = {"Rahul": 78, "Alice": 92, "Bob": 45, "Eve": 88, "ram":98 ,"raj":53})
print(result)

# Q5. Write two functions:

# encode(text) → replaces every vowel with *
# decode(text, original) → restores the original vowels back

# encode("hello")          → "h*ll*"
# decode("h*ll*", "hello") → "hello"
                  
def encode(text):
      vowels='aeiou'
      result=""
      for i in text:
            if i in vowels:
                  result+="*"
            else:
                  result+=i

      return result


out=encode("hello")
print(out)