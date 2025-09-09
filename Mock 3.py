                  #Section A – Theory Questions 

'''
1. Differentiate between mutable and immutable data types in Python with two examples each.
-->In mutable data type can br changeble you can add remove insert append the value in the 
programm
Ex:my_list = [1, 2, 3]
my_list[0] = 10  # Now: [10, 2, 3]
These cannot be changed after creation — any modification creates a new object.
EX:my_tuple = (1, 2, 3)
# my_tuple[0] = 10  
-----------------------------------------------------------------------------------------------

2. What is the output type of a conditional expression in Python? Explain with an example.
-->A conditional expression (also known as a ternary operator) in Python returns the value 
based on a condition, and the output type depends on the values being returned, not the condition.
EX:
x = 10
y = "Positive" if x > 0 else "Negative"
print(type(y))
------------------------------------------------------------------------------------------------

3. Why is the range() function not returning a list in Python 3? How can you convert it to a list?
-->n Python 3, the range() function returns a range object — not a list — to save memory and improve 
performance, especially for large sequences.
EX:
r = range(5)
my_list = list(r)
print(my_list)  # Output: [0, 1, 2, 3, 4]

--------------------------------------------------------------------------------------------------

4. Describe the difference between is and == operators with an example.
-->== checks if the values are equal.

is checks if both variables point to the same object in memory.

Ex:
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)   # True → because the values are equal
print(a is b)   # False → because they are different objects in memory
---------------------------------------------------------------------------------------------------

5. Explain how Python evaluates chained conditions like 5 < x < 10.
-->Python allows chaining of comparisons like in math.

a < b < c is the same as (a < b) and (b < c).

It's efficient and more readable.
----------------------------------------------------------------------------------------------------

6.What is list comprehension? How does it improve code readability and performance?
-->List comprehension is a concise way to create lists in Python using a single line of code, 
often replacing longer for loop structures.

Syntax:
python
Copy
Edit
[expression for item in iterable if condition]

1. Readability
More compact and expressive

Easy to understand "what" is being done (like a mathematical set builder)

Cleaner than writing multiple lines

2. Performance
Executes slightly faster than regular loops due to internal optimizations

Avoids repeated method calls like append()

--------------------------------------------------------------------------------------------------------------

7. Describe how break behave inside loops.
-->The break statement is used to immediately exit a loop, before it finishes all its iterations.
Ex:
i = 1
while i <= 10:
    if i == 6:
        break
    print(i)
    i += 1
---------------------------------------------------------------------------------------------------------------

8. Write a note on the types of numeric data types in Python and how they differ in memory/storage.
-->Python supports three main numeric data types, each designed for specific purposes and with different memory 
characteristics
-----------------------------------------------------------------------------------------------------------------

9. Explain how Python internally executes for item in iterable : loops.
-->The for item in iterable: loop in Python is built on top of Python’s iterator protocol. Under the hood, it uses 
iter() and next() functions to fetch each item from the iterable.

-----------------------------------------------------------------------------------------------------------------

10. Can a tuple contain a list? If so, can that list be modified?
--> tuple can contain a list — and that list can be modified, even though the tuple itself is immutable.
EX:
t = (1, 2, [3, 4])
t[2].append(5)
print(t)

'''

          #Section B – Correct the Code 
'''
1.


nums = [1, 2, 3]
nums.append(4)
print(nums)

2.


a = int(input("Enter number: "))
if a % 2 == 0:
    print("Even")
else:
    print("Odd")

3.
total = 0
for i in range(1, 5):
    total += i
print(total)

4.

x=int(input("Enter a number:"))
if x == 10:
    print("x is 10")
else:
    print("X is not 10")

5.

data = [1, 2, [3, 4, [5, 6]]]

l=[]

for x in data:
    if type(x)==list:
         for y in x:
            l.append(y)
    else:
          l.append(x)
print(l)


6.


for i in range(5):
 print(i)


7.


x = 5
y = 5
if x == y:
    print("Equal")


8.


def fact(n):
    if n == 0:
        return 1
    return n *fact(n - 1)
print(fact(5))

9.

lst = [i for i in range(1,50) if i % 2 == 0]
print(lst)

10.
n = int(input("Enter a number: "))
for i in range(1, 10):
    print(n*i)
'''

           #Section C – Write the Code

 #1. Write a program to check no is prime or not given by user.  

'''n=int(input("Enter a number :"))
cout=0
for x in range(2,n):
    if n % x == 0:
        cout+=1

if cout == 0 and n > 1:
     print("This is prime number")  
else:
    print("This not prime number")
'''

#2. Write a program to check whether a given number is a strong number.

'''n=input("Enter a number :")
l=len(n)
n=int(n)
temp=n
arm=0
while n != 0:
    d=n%10
    arm=arm+d**l
    n=n//10

if arm == temp:
    print("This is Armstrong Number")
else:
    print("Not arm strong Number")'''

#3. Write a loop to print numbers from 100 to 1 that are divisible by 3 and 5.

'''for x in range(100,0,-1):
    if x % 3 == 0 and x % 5 == 0:
     print(x)
'''

#4. Write a list comprehension that returns the squares of all odd numbers from 1 to 50.


'''l=(x**2 for x in range(1,50) if x % 2 != 0)
for i in l:
 print(i)'''

#5. Given a nested list, write a function to flatten it completely. (e.g. [1, [2, [3, 4]], 5] → [1, 2, 3, 4, 5])



'''l = [1, [2, [3, 4]], 5]
h = []

def flatten(lst):
    for x in lst:
        if isinstance(x, list):
            flatten(x)
        else:
            h.append(x)  

flatten(l)
print(h)
'''
#[1, 2, 3, 4, 5]

#6. Write a function to check if a no is a palindrome or not given by user.

'''n=int(input("Enter a number :"))
temp=n
res=0
while n != 0:
    d=n%10
    res=res*10+d
    n=n//10

if temp == res:
    print("Paildrome Number")
else:
      print("Paildrome is not Number")      '''


#7. Write code to generate the following pattern:
'''     1
      1 2 
    1 2 3 
  1 2 3 4 '''

'''row=4
for x in range(1,row+1):
    for y in range(row-x):
        print(" ",end=" ")
    for k in range(1,x+1):
        print(k,end=" ")
    print()        '''


#8. Create a dictionary comprehension that creates keys as numbers 1 to 5 and values as their cubes.

'''x = {x: x**3 for x in range(1, 6)}
print(x)'''

# 9. Write a function to calculate the factorial of a number without recursion.


def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

num = int(input("Enter a number: "))
print("Factorial:", factorial(num))



#10. Write a code to print Fibonacci series between 100 to 500.

'''a = 0
b = 1

while True:
    c = a + b
    if c > 500:
        break
    if c >= 100:
        print(c)
    a, b = b, c
'''