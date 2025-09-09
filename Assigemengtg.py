# Assigement 1

'''length=int(input("Enter A number : "))
breath=int(input("Enter a number : "))

area = length*breath
parameter = 2 * (length + breath)

print("Rectangl of area",area)
print("parameter of area",parameter)
'''
#Assigement 2
'''
principle=int(input("Enter a principle :"))
rate=int(input("Enter a Number : "))
time=int(input("Enter a number "))

amount=principle*(1+rate/100)**time
compount_intrest=principle * rate * time

print("This is the priciple",amount)
print("This is the interst",compount_intrest)
'''
#Assigement 3
'''
a=int(input("Enter a Number :"))
b=int(input("Enter a Number :"))

print(f"{a} + {b}",a+b)
print(f"{a} - {b}",a-b)
print(f"{a} * {b}",a*b)
print(f"{a} / {b}",a/b)
print(f"{a} % {b}",a%b)
print(f"{a} // {b}",a//b)

'''

#Assigement 4
'''
original=12000
discount=20

price=discount/original*100
p=original-price

print("Original price after discount",price)
print("Original price after discount",p)
'''
#Assigement 5
'''
minutes=int(input("Enter a minutes "))

hours=minutes // 60

deff=minutes % 60

hours=int(hours)
deff=int(deff)

print("print total hours",hours)
print("total remaing minuts",deff)
'''

#Assigement 6
'''
a=7
a+=10
print("a+=10",a)
a-=10
print("a-=10",a)
a*=10
print("a*=10",a)
a/=10
print("a/=10",a)
a%=10
print("a%=10",a)
a//=10
print("a//=10",a)
a**=10
print("a**=10",a)
'''

#Assigement 7
'''
a=35000
a*=15

print("after the encreament",a)
'''

#Assigement 8
'''
a=100
print("Value",a)
a//=3
print("Value2",a)
a**=4
print("Value",a)
a&=4
print("Value4",a)
'''
#Assigement 9
'''
balance=10000
balance+=1000
print("After deposit",balance)
balance-=1000
print("After  withdraw the money",balance)
'''

#Assigement 10
'''
score=0
r1 = 5
r2 = 10
r3 = 7
r4 = 9
r5 = 3
Total=score+r1+r2+r3+r4+r5
score += r1
print("First Round",score)
score += r2
print(f"Second Round",score)
score += r3
print("Third Round",score)
score += r4
print("Fourth Round",score)
score += r5
print("Fifth Round",score)
print("Total score==",Total)
'''

#Assigement 11
"""
a=int(input("Enter a number 1 : "))
b=int(input("Enter a Number 2 :"))

print(f"{a} < {b} = {a<b}")
print(f"{a} > {b} = {a>b}")
print(f"{a} == {b} = {a==b}")
print(f"{a} != {b} = {a!=b}")
"""

#Assigement 12
'''
number=int(input("Enter a number"))

result=number > 100 
result2= number < 500
print("The answer is Greater than 100=",result)
print("The answer is Less then 500=",result2)
'''
#Assigement 13
'''
person1=int(input("Enter a age = :"))
preson2=int(input("Enter a age =: "))

age=person1 == 20
age2=preson2 != 20

print("The person is same age",age)
print("The person is not same age",age2)
'''

#Assigement 14
'''
sub1=10
sub2=20
sub3=23
sub4=44
sub5=43
sum=sub1+sub2+sub3+sub4+sub5
average=sum/5

marks=average >sum

print("The total marks of student",sum)
print("The Avarage of student",average)
print ("the greater then ",marks)
'''

#Assigement 15
'''

year = int(input("Enter a year: "))

leap = (year % 4 == 0) and ((year % 100 != 0) or (year % 400 == 0))

result = ("Not a Leap Year", "Leap Year")[leap] 

print("Result:", result)
'''

#Assigement 16
'''
age = int(input("Enter your age: "))
nationality = input("Enter your nationality: ").strip().lower()

eligible = (age >= 18) and (nationality == "indian")


result = ("Not eligible for the vote", "You are eligible for the vote")[eligible]

print(result)

'''
#Assigement 17

'''

num = int(input("Enter a number: "))

result = num > 0 and num % 2 == 0

print("Is the number positive and even?", result)

'''

#Assigement 18
'''
student = input("Are you a student? (yes/no): ").lower()
id_card = input("Do you have an ID card? (yes/no): ").lower()

if student == "yes" and id_card == "yes":
    print("Entry allowed")
else:
    print("Not allowed")
    '''

#Assigement 19
'''
speed = input("Are you a over speed (yes/no): ").lower()
alchole = input("Do you have drunk alcohol (yes/no): ").lower()
seatbelt = input("Do you have seatbealt (yes/no): ").lower()

if speed == "yes" and alchole == "No" and seatbelt == "yes" :
    print("You not braking rules")

else:
    
    print("You breaking rules")

'''

#Assigement 20

#password = input("Enter your password: ")
'''
# Check conditions
is_long = len(password) >= 8
has_digit = any(char.isdigit() for char in password)
has_letter = any(char.isalpha() for char in password)

if is_long and has_digit and has_letter:
    print("Password is valid.")
else:
    print("Invalid password. Must be at least 8 characters and contain both letters and digits.")
'''

#Compare the ages of two persons and print who is elder or if they are of the same age.

"""person1=int(input("Enter a age = :"))
preson2=int(input("Enter a age =: "))

print(f"The person1 is elder : {person1 < preson2}")
print(f"The person2 is elder : {preson2 < person1}")
print(f"The both are same age : {person1 == preson2}")
"""

# New Assigement 4

# Assigement 1


"""name="Yogesh"
age=21
grade=87
print(f'''
 Name of student=:{name}    
Age of student  =:  {age}
Grade of student=: {grade}
         ''' )
         """

# Assigement 2

'''a = int(input("Enter a number a = :"))
b = int(input("Enter a nuber  b = : "))
sum = a + b
difference = a - b 
product = a * b
division = a / b
print(f"""
{sum}
{difference}
{product}
{division}
       """)
'''

# Assigement 3

'''num = 3
double = num * 2
print(f"""
      Double of 3 {double} 
      """)'''

# Assigement 4

'''price=32.000

print(f"""
 The price of product {price:.2f}
""")'''

# Assigement 5

'''name=input(" Enter a name =:")
age=input(" Enter a age =:")

print(f"Hello {name}! You are {age} years old.")'''

# Assigement 6

'''a=int(input("Enter a value 1 :"))
b=int(input("Enter a Value 2 :"))

print("Before swappinng 1 :",{a})
print("Before swappinng 2 :",{b})

a,b=b,a

print("Affter swappinng 1 :",{a})
print("Affter swappinng 2 :",{b})
'''

# Assigement 7

'''name=str(input("Enter a name : "))
surname=str(input("Enter a surnam :"))

print(f"""{name},{surname}""")'''

# Assigement 8

'''city=str(input("Enter a City : -"))
temp=int(input("Enter a City : -"))

print(f"""
The temperature in {city} is {temp}°C.
""")'''

# Assigement 9

'''length=int(input(" Enter a number 1 :"))
width=int(input(" Enter a number 1 :"))

rect=length*width

print(f"""
 The Area of rectangel {rect}

""")'''

# Assigement 10

'''a=150.0

print(f"""
Three rounded decimal {a:.3f}
""")'''

# Assigement 11

'''l=[11,22,33,44]

print("After slicing",l[:3])'''

# Assigement 12

'''l=[11,22,33,44]

print("After slicing",l[::-1])

'''

# Assigement 13

'''list=[1,2,3,4,5,6,7,8,9,10]

print("All Alternate",list[::2])'''

# Assigement 14

'''list=[10,20,30,"Kalpesh",44,5.5]
print("After slicing",list[-3:])'''

# Assigement 15

'''l=[22,33,44,55,66,77,88,99]

print("Afer slicing",l[:2:-2])'''


# Assigement 16

'''list=[10,20,30,"Kalpesh",44,5.5]

new=list[:5]

print("New list",new)
'''
# Assigement 17
'''
list=[10,20,30,"Kalpesh",44,5.5]
print("Reverse order list",list[::-1])'''

# Assigement 18

'''list=[10,20,30,40,50,60,70,80,90]

list[2]='Python'
list[5]='Python'
list[8]='Python'

print("Updated list",list)

'''

# Assigement 19
'''
list=[10,20,30,40,50,60,70,80,90]

print("Print",list[1::2])
'''

# Assigement 20

'''list=[10,20,30,40,50,60,70,80,90]

print("Remove all 3 element",list[:-3])'''

# Assigement 21

'''list=[10,20,30,40,50,60,70,80,90]

print("Sublist",list[3:8])'''

# Assigement 22

'''list=[1,2,3,4,5,6,7]

list[2:5] = [10, 20, 30]

print("Updated list ",list)

'''

# Assigement 23

'''list=[10,20,30,40,50,60,70,80,90]

print("Skkiping every second element",list[::2])'''

# Assigement 24

'''list=[10,20,30,40,50,60,70,80,90]

print("Skkiping every second element",list[::-1])'''

# Assigement 25


'''my_list = [5, -3, 8, -1, 0, -7, 4]


my_list[1]=0
my_list[3]=0
my_list[5]=0

print("Updated list:", my_list)
'''

# Assigement 26

'''list=[10,20,30,40,50,60,70,]

print("first and last",list[2::-1])'''


# Assigement 27

'''list=[10,20,30,40,50,60,70,]

list[:3] = 1,2,3

print("modify list",list)'''

# Assigement 28

'''list=[10,20,30,40,50,60,70,]

print("New sub lisr",list[::3])'''
# Assigement 29 

'''list=[10,20,30,40,50,60,70,]

print("Delete element ",list[::2])

#Assigement 30

my_list = [1, 2, 3, 4, 5, 6]

mid = len(my_list) // 2

first_half = my_list[:mid]
second_half = my_list[mid:]

my_list = second_half + first_half

print("Swapped list:", my_list)'''

# Assigement 5


# Assigement 1

'''t=(1,2,3,4,)

print(t[2])
'''

# Assigement 2

'''tuple=(100,)

print(type(tuple))'''

# Assigement 3

'''a=(10,20,30,40)

print(a[3])'''


# Assigement 4

'''b=('apple','banana','cherry','date')

print(b[1])'''


# Assigement 5

'''b=('apple','banana','cherry','date','papaya')

print(len(b))'''

# Assigement 6

'''c=(1,3,5,7,9,11)

print(c[2:5])'''

# Assigement 7

'''d=(10,20,30,40,50)

print(d[::-1])

'''

# Assigement 8 


'''e = ('a', 'b', 'c', 'd', 'e', 'f')

print(e[::2])
'''

# Assigement 9

'''f = (100, 200, 300, 400, 500)

print(f[-4:-1])'''

# Assigement 10

'''g = ('x', 'y', 'z', 'u', 'v')

print(g[:3])'''

# Assigement 11

'''h = (1, (2, 3), 4)

print(h[1][1])'''

# Assigement 12

'''i = ((1, 2), (3, 4), (5, 6))

print(i[1][1])'''

# Assigement 13

'''j = ('A', ('B1', 'B2'), 'C')

print(j[1])'''

# Assigement 14
'''
t=(1,2,[0,'Yogesh',4,5,('Patil')])
# Steve Wozniak

print(t[2][1],t[2][4])'''

# assigement 15

'''k = (10, 20, 30)

k[1]='Patil'

print(k)'''


# Assigement 16

'''list=(1,2,3,)
print(type(list))'''

# Assigement 17

'''l=[1,2,3,4]

l[1]='yogesh'
l = tuple(l)
print(type(l))'''


# Assigement 18

'''l=(1,2,3,4)

l.append(5)

print(l)
'''

# Assigement 19
'''l1=(1,2)
l2=(3,4)
l3 = l1 + l2
print(l3)'''

# Assigement 20

'''m = (1,3,5,7)

print(5 in m)'''

# 6 Assigement 

'''s={1,2,3,4,5,6}
print(type(s))
print(s)'''

# Assigment 2

'''s={1, 2, 2, 3}

print(s)# only unique are allowed '''

# Assigement 3

'''s = {}
s=set()
print(type(s))
print(s)'''

# Assigement 4

'''s=[10, 20, 10, 30, 20]
s=set(s)
print(s)'''

# Assigement 5

''''a = {}
print(type)'''

# Assigement 6

'''b = {1,2,3}
b.add(4)
print(b)'''

# Assigement 

'''b = {1, 2, 3}
b.remove(2)
print(b)'''

# Assigement 8

'''b = {1, 2, 3}
b.add(4)
print(b)
b.discard(4)
print(b)'''

# Assigement 9

'''b = {1, 2, 3}

b.pop()

print(b)
'''

# Assigement 10

'''c = {10, 20, 30}
c.clear()
print(c)'''

# Assigment 11 

'''set1 = {1, 2, 3}
set2 = {3, 4, 5}
set3 = set1.union(set2)
print(set3)'''

# Assigement 12

'''set1 = {1, 2, 3}
set2 = {3, 4, 5}
set3 = set1.intersection(set2)
print(set3)'''

# Assigement 13

'''set1 = {1, 2, 3}
set2 = {3, 4, 5}
set3 = set1.difference(set2)
set4 = set2.difference(set1)
print(set3)
print(set4)'''


# Assigement 14

'''set1 = {1, 2, 3}
set2 = {3, 4, 5}
set3 = set1.symmetric_difference(set2)
print(set3)
'''

# Assigement 15

'''set1 = {1, 2, 3}
set2 = {1, 2, 3, 4, 5}

set3 = set1.issubset(set2)
print(set3)'''


# Assigement 16

'''set1 = {1, 2, 3}
set2 = {3, 4, 5}
set3 = set1.isdisjoint(set2)

print(set3)
'''

# Assigement 17


'''set1 = {1, 2, 3}
set2 = {3, 2, 4}
set3 = set1 == set2
print(set3)'''

# Assigement 18

'''l=['a', 'b', 'a', 'c', 'b']
l=set(l)
l=list(l)
print(l)'''

# Assigement 19

'''set1 = "education"
vowel = {'a','e','i','o','u'}

s = set(set1) & vowel
print(s)



# Assigement  20


set1 = [1, 2, 3]
set2 = [3, 4, 5]
set1 =set(set1)
set2 =set(set2)
set3 = set1.intersection(set2)
set3 = list(set3)
print(set3)

'''

# Assigement 7

# Assigement 1

'''c = {'name':'Yogesh','age':21,'city':'Amalner'}

print(c)'''

# Assigement 2

'''person = {'name': 'Ali', 'age': 25, 'city': 'Lahore'}
print(person['age'])

'''

# Assigement 3

'''person = {'name': 'Ali', 'age': 25, 'city': 'Lahore'}

person.update({'city':'karachi'})

print(person)'''

# Assigement 4

'''person = {'name': 'Ali', 'age': 25, 'city': 'Lahore'}

person  ['profession']  = 'Engineer'

print(person)'''

# Assigement

'''person = {'name': 'Ali', 'age': 25, 'city': 'Lahore'}

del person['age']

print(person)'''

# Assigement 6


'''person = {'name': 'Ali', 'age': 25, 'city': 'Lahore'}

print(person.get('skill'))
'''

# Assigement 7

'''key=['a', 'b', 'c']
value=[1, 2, 3]

my_dict = dict(zip(key, value))

print(my_dict)
'''

# Assigement 8

'''person = {'name': 'Ali', 'age': 25, 'city': 'Lahore'}


for key in person :

    print(key)'''

# Assigement 9

'''person = {'name': 'Ali', 'age': 25, 'city': 'Lahore'}


for values in  person.values() :

    print(values)'''

# Assigement 10


'''person = {'name': 'Ali', 'age': 25, 'city': 'Lahore'}


for keys,values in person.items():
  
  print(f"{keys} {values}")
'''

# Assigement 11

'''person = {'name': 'Ali', 'age': 25, 'city': 'Lahore','salary':2500}
if 'salary' in person :
    print("Salary exit in dict")
else :
    print("Salary not exit in dict")    '''

# Assigement 12

'''emp1 = {'name':'Yogesh','age':20,'emp2':['name','Nikhil','age',34]}

print(emp1)'''

# Assigement 13

'''emp1 = {'name':'Yogesh','age':20,'emp2':{'name':'Nikhil','age':34}}

print(emp1['emp2']['age'])
'''

# Assigement 14

'''d1 = {'a': 1, 'b': 2} 
d2 = {'c': 3, 'd': 4}
d1.update(d2)
print(d1)'''

# Assigement 15

'''d1 = {'a': 1, 'b': 2,'c':3} 
d1.pop('c')
print(d1)
'''

# Assigement 16

'''d1 = {'a': 1, 'b': 2,'c':3} 
d1.popitem()
print(d1)

'''

# Assigement 17

'''d={1: 1, 2: 2, 3: 3, 4: 14, 5: 25}
for key in d:
    d[key] = d[key] ** 2

    print(d)
'''

# Assigement 18

str = 'banana'

#not understand

#  Assigement 19
'''d={1: 1, 2: 2, 3: 3, 4: 14, 5: 25}
for keys,value in d.items() :
 if keys % 2 == 0 :
    print(f"{keys} is even")
else :
    print(f"{keys} is not even")'''


#not covered

#practice


'''person=int(input("Enter a age :"))
if person >= 18:
    print("Person Eligible for the vote")
elif person <= 18:   
    print("Person not Eligible for the vote")
'''
'''number=int(input("Enter a number :"))

if number % 3==0 and number % 6 == 0:
    print(f"{number} is divible by both")
else :
    print(f"{number} is not divible by both")

'''

'''number=input("Enter a letter :")
if number in 'a''e''i''o''u':
        print(f"{number} leteer in vowel")
else:        
        print(f"{number} leteer in  not vowel")
       '''

'''username=input("Enter a name")
password=input("Enter a password")
if username == password :
    print("Both are same")
else:
    print("not same")    '''

'''number=int(input("Enter a Number :"))
if number >= 10 and number <= 50 :
    print(f"{number} is in range")
else:
    print(f"{number} is not in range")    '''

'''a=int(input("Enter a Number :"))
b=int(input("Enter a Number :"))
c=int(input("Enter a Number :"))
'''
'''if  (a>b and a>c)  :
    print(f"Number {a}  is largest")
elif (b>a and b>c):
    print(f"Number {b}  is largest") 
else:
      print(f"Number {c}  is largest") 

'''
'''student=input("Enter a person yes/ : ")
id=input("Enter a id yes/no:")
if student == 'yes' and id == 'yes' :
    print("Enery allowed")
else:
    print("Not allowed")    
'''
'''a=int(input("Enter a marks :"))
if a >= 90 :
    print(f"Grade is A")
elif a >= 70 :
    print(f"Grade is B")
else:
    print(f"Grade is C")'''

'''i=0
while i <= 9:
    print(i)
    i+=1'''

# Assigemene 7

# Assigement 1

'''num=int(input("Enter a number :"))
if num > 0 :
    print("Number is positive",num)
elif num == 0 :
    print("Number is Zero",num)
else :
    print("Number is negative",num)        
'''

# Assigement 2

'''num=int(input("Enter a number :"))
if num %2 ==0 :
    print("Number is even",num)
else:
    print("Number is odd",num)    '''

# Assigement 3

'''num=int(input("Enter a number :"))
if num % 5 ==0 :
    print("Number is Divisible by 5 :",num)
else:
    print("Number is not divisible 5 :",num) '''

# Assigement 4

'''num=int(input("Enter a number :"))
if 10 < num < 100:
    print("Number in 10 to 100")
else:
    print("Number is not 1 to 100")    '''

# Assigement 5

'''a = "Python"
if a  == 'Python':
    print("String is equal")
else:
    print("String not Equal")    
'''

# Assigement 6

'''num=int(input("Enter a Age :"))
if num > 18 :
    print("You are Eligible for the vote")
else :
    print("You not eligible for the vote")'''

# Assigement 7
'''
l=[1,2,3,4,5,6,7,8]
if len(l) == 5:
    print("Length is 5")
else:
    print("Length is not 5")    '''

# Assigement 8

'''a=input("Ente a vowel :")
vowel='a''e''i''o''u'
if vowel == a:
    print("Letter in Vowel")
else:
    print("Letter in not vowel ")    '''

# Assigement 9

'''num=int(input("Enter A number :"))
if num %3==0: 
    if num%7==0:
        print(f"{num}  multiple by both")
    else:
        print(f"{num} is multiple only 3 ")
else :
    if num % 7==0:
        if num  %  3 == 0:
            print(f" {num} Number multiple only 7")   
        else:
            print(f"{num} Number multiple by both")
    else:
        print(f"{num} number is not multipe by both")
'''

# Assigement 10

'''temp=int(input("Enter a tempreturec:"))
if temp > 30:
    print("It is hot")
else:
    print("It is not hot")   '''

# Assigemenr 11
'''
num=int(input("Enter the Number :"))
if num == 0:
    print("It is Zero")
else:
    print("Is not Zero")    '''

# Assigement 12

'''l='Yogesh'
if l == l.capitalize():
    print("Is is upper case")
else:
    print("Is not upper case")    '''

# Assigement 13
'''num=int(input("Enter  number "))
num1=int(input("Enter 1 number "))
if num > num1 :
    print("Num is Larger")
else:
    print("Num1  is Larger")    '''

# Assigement 14
'''year=int(input("Enter a Year :"))
if year > 2000:
    print("Given Greater is than 2000")
else:
    print("Is not Greater 2000")'''

# Assigement 15

'''a=input("Enter a letter :")
b=input("Enter a letter :")
if a == b:
    print("String is Equal")
else:
    print("String is not")    '''

# Assigement 16

'''num=int(input("Enter a number : "))
if num > 0:
    print("Numbee is Positive")
elif num  < 0:
    print("Number is negative") 
else:
    print("Number is Zero") '''

# Assigement 17

'''mark=int(input("Enter a marks :"))      
if mark > 40:
    print("Pass")
else:
    print("Fail")    '''

# Assigement 18

'''num=input("Enter a number : ")
if num.isnumeric():
    print("Numeris")
else:
    print("Is numeric")    '''

# Assigement 19

'''l=input("Enter a letter :")
if len(l) == 4 :
    print("Valid")
else:
    print("Not valid")    '''

# Assigement 20


'''list=[1,2,3,4,5,6,7,8,9,10]
if 10 in list:
    print("Number is contains")
else:
    print("not contain")   '''

 # Assigement 8

 # Assigement 1

'''num=int(input("Enter A number : "))
if num > 0:
    if num % 2 == 0:
        print("Number is Positive and even")
    else:
        print("NUMBER is positive but not even")    
else:
    if num % 2 == 0:
        if num > 0:
            print("Number is positive and Even")
        else:
            print("Number is Even But not positive")
    else:
        print("Not Positive And Even")            

'''

# Assigement 2

'''num=int(input("Enter a Number :"))
if num > 50 :
    if num % 5 == 0:
        print("Number is Greater 50 and divisible 5 ")
    else:
        print("Number is Greater than 50 But not Divisible by 5")    
else:
     if num % 5 == 0:
         if num > 50 :
             print("Number is Greater is 50 and divisible by 5")
         else:
             print("Number is divisible by 5 but not Greater")
     else:
         print("Number is not Greater and Not divisible 5")'''

# Assigement 3

'''age=int(input("Enter A age :"))
na=input("Enter a Nationlity")
if age > 18:
    if na == "Indian":
        print("Eligible for the vote")
    else:
        print("Not Eligible for the vote and not indian nationality")    
else:
    print("Age is not Greater than 18")
             '''

# Assigement 4

'''num=int(input("Enter a Number :"))
if num >= 0:
    if num == 0:
        print("Number is Zero")
    else:
        print("Number is Positive")
else:
    print("Number is Negative")        '''

# Assigement 5

'''num = int(input("Enter a number: "))

if num % 2 == 0:
    if num % 3 == 0:
        print("Number is multiple of both 2 and 3")
    else:
        print("Number is multiple of 2 only")
else:
    if num % 3 == 0:
        print("Number is multiple of 3 only")
    else:
        print("Number is not a multiple of 2 or 3")
'''

# Assigement 6

'''vow=input("Enter a letter : ")
vowel=['a','e','i','o','u']
if vow.isalpha():
    if vow in vowel:
        print("Vowel")
    else:
        print("Letter but not vowel") 
else:
    print("not letter")           '''

# Assigement 7

'''username=['ADDMIN','addmin']
password=123456
user=input("Enter the user name : ")
pas=int(input("Enter ther passwore  :  "))
if user in username:
    if pas == password:
        print("Login Succeful")
    else:
        print("Incorrect Password")    
else:
    print("User name not valid")        '''

# Assigement 8

'''temp=int(input("Enter a number  :  "))
if temp >= 0:
    if temp >= 30:
        print("It is hot")
    else:
        print("Normal")    
else:
         print("Freezing")   '''

# Assigement 9

'''num=int(input("Enter a Number :"))
if num > 100:
    if num < 200:
        print("number is greater than 100 and less tan 200")
    else:
        print("Number is greater than 100 but not less than 200")    
else:
    print("not greater than 100")        '''

# Assigement 10

'''list=[15,2,3,4,5,11]
if len(list) != 0:
    if list[0] > 10:
        print("First element is greater than 1o")
    else:
        print("First element less than 10")
else:
    print("Empty")        
'''

# Assigement 11

'''a=int(input("Enter a number :"))
b=int(input("Enter a number :"))
if a >b:
    if (a-b) > 5:
        print(f"A i greater than b with the ddifferencr{a-b}")
    else:
        print(f"a is greater then b but is not greater than 5")    
else:
    print("A is Greater than b")        
'''

# Assigement 12

'''mark=int(input("Enter a marks :"))
if mark > 80:
    if mark < 90:
        print("Grade A")
    else:
        print("Grade B")    
else:
    print("Grade is C")        
'''

# Assigement 13

'''ch=input("Enter a String ")
if len(ch) != 0:
    if ch[0].isupper():
       print("first is uppercase")
    else:
       print("Not uppercase") 
else:
    print("String is empty")       
    '''

# Assigement 14

'''num = int(input("Enter a number: "))

if 1 <= num <= 100:
    if num % 4 == 0 and num % 6 == 0:
        print("Number is between 1 and 100 and divisible by both 4 and 6")
    else:
        print("Number is between 1 and 100 but not divisible by both 4 and 6")
else:
    print("Number is not between 1 and 100")
'''
# Assigement 15

'''age=int(input("Enter Age :"))
working = 'yes'
if age >= 60:
    if working == 'yes':
     print("Senoir Working")
    else:
        print("senior retired")
else:
    print("age less than 60")         '''

# Assigement 16

'''num=int(input("Enter A number :"))
if num % 2 != 0:
    if num >100:
        print("odd is greater than 100")
    else:
        print("odd but less than 100")    
else:
    print("Not odd")        '''


'''# Assigement 17
a = int(input("Enter value for Member A: "))
b = int(input("Enter value for Member B: "))
c = int(input("Enter value for Member C: "))

if a > c:
    if b > c:
        print("A and B are greater than C")
    else:
        print("Only A is greater than C")
else:
    if b > a:
        if c > a:
            print("B and C are greater than A")
        else:
            print("Only B is greater than A")
    else:
        print("No two members are greater than the third")'''




# Assigement 18

'''pas=input("Enter a password :")
if len(pas) >= 8:
    if pas.isnumeric():
        print("Valid")
    else:
        print("Not valid ")  
else:
    print("Not 8 characters")          
'''

# Assigement 19


'''sentence=input("Enter a sentence")
if len(sentence) > 20 :
    if 'python' in sentence:
        print("The sentence is long and contains 'Python")
    else:
        print("The sentence is long but does not contain 'Python'.")
else:
        print("The sentence is not longer than 20 characters.")    
'''

# Assigement 9

 # Assigement 1

'''i=0
while i < 11:
    print(i)
    i+=1'''

# Assigement 2
'''
i = 0
while i <= 20:
    if i % 2 == 0:
        print(i)
    i += 1
'''

# Assigement 3

'''i=10
while i >=1:
     print(i)
     i-=1'''

# Assigement 4

'''total = 0

while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    total += num

print("Total sum is:", total)
'''

# Assigement 5

'''i = 0
while i <= 20:
    if i % 2 == 0:
        print(i)
    i += 1


'''

# Assigement 6

'''num = int(input("Enter a number: "))
num = abs(num); count = 0
while num != 0:
    num //= 10
    count += 1
print("Digits:", count if count != 0 else 1)'''

# Assigement 7

'''no=int(input("Enter a number :"))
i=1
prod=1
while i <= no:
    prod*=i
    i+=1
print("Factorial Number",prod)  '''  


# Assigment 8

'''i = 1
while i > 50:
    if i % 2 != 0:
        print(i)
    i += 1
'''

# Assigement 9

'''n = int(input("Enter a number: "))
i = 1
total = 0

while i <= n:
    total += i
    i += 1

print("Sum is:", total)

'''

# Assigement 10

'''correct_password = "python123"
user_input = ""

while user_input != correct_password:
    user_input = input("Enter the password: ")

print("Access granted!")
'''


# Assigement 11

'''i=50
while i > 10:
    print(i)
    i-=1

'''

# Assigement 12

'''i=7
while i<=100:
    print(i)
    i+=1'''

# Assigement 13

'''num = int(input("Enter a number: "))
sum = 0

while num > 0:
    digit = num % 10
    sum += digit
    num = num // 10

print("Sum of digits:", sum)'''

# Assigement 14


'''total = 0
count = 0

while True:
    num = int(input("Enter a number (-1 to stop): "))
    if num == -1:
        break
    total += num
    count += 1

if count > 0:
    average = total / count
    print("Average is:", average)
else:
    print("No numbers were entered.")

'''
# Assigement 15

'''num = int(input("Enter a number: "))
count = 0

while num > 0:
    digit = num % 10
    if digit == 3:
        count += 1
    num = num // 10
print("Digit 3 appears", count, "times.")'''

# Assigement 16

'''num = int(input("Enter a number: "))
i = 1

while i <= 10:
    print(num, "x", i, "=", num * i)
    i += 1'''

# Assigement 17


'''while True:
    user_input = input("Enter something (type 'exit' to stop): ")
    if user_input.lower() == "exit":
        break
    print("You entered:", user_input)
'''

# Assigement  9

# Assigement 1

'''for x in range(1,11):
    print(x)'''

# Assigement 2

'''for x in range(2,21):
    if x % 2 == 0:
        print(x)
'''

# Assigement 3
'''sq=0
for x in range(1,11):
    sq=x*x
    print(f" {x} Squre",sq*x)
'''

# Assigement 4

'''c=5
for x in range(1,11):
    print(f"{c} * {x} = ",c*x)'''


# Assigement 5

'''for x in range(10,0,-1):
    print(x)'''

# Assigement 6

"""for x in range(1,11):
    if x % 2 == 0:
        print(f"{x} is Even")
    else:
        print(f"{x} is odd Number")"""


# Assigement 7

'''for x in range(1,30,3):
 print(x)
'''

# Assigement 8

'''for x in range(100,49,-1):
    if x % 5 == 0:
        print(f"{x} is diviible 5")
    else:
        print(f"{x} is not diviible 5")
'''
# Assigement 9
  
'''for x in range(5):
    print("Hello")
'''

# Assigement 10

'''for x in range(1,51):
    if x % 12==0 :
        print(f"{x} is dividible 3 an 4")'''

# Assigement 11
'''sq=0
for x in range(1,11):
    sq=x*x*x
    print(f" {x} cube ",sq)
'''

# Assigement 12

'''for x in range(1,101):
    if x % 9==0:
        print(f"{x} is divisible by 9")
    else:
        print(f"{x} is divisible not by 9")

'''
# Assigement 13

'''for x in range(0,9):
 print(x)
'''

# Assigement 14
'''for x in range(1,101):
    if x % 10==0:
        print(f"{x} is divisible by 10")
    else:
        print(f"{x} is divisible not by 10")

'''

# Assigement 15

'''for x in range(6,61,6):
    print(x)
'''

# Assigement 16

'''for x in range(20,41,4):
    print(x)

'''
# Assigement 17

'''for x in range(50,101):
    if x % 7 == 0:
        print(f"{x}  divible 7")
    else:
        print(f"{x} not divible 7")'''

# Assigement 18
'''for x in range(10,0,-1):
    print(x)
 '''

# Assigement 19
'''sum=0
for x in range(1,100):
  sum+=x
  print(sum)
'''
# Assignment 20
'''for x in range (10,100):
    print(x)
'''

# Assigement 11

# Assigement 1
'''
n=int(input("Enter a number  :"))
temp=n
sum=0
while n != 0:
    d=n%10
    temp=sum
    n=n//10
print(f"{temp} total digit of sum { sum}")    '''


# Assigement  12

# Assigement 1

'''rows=5

i=1
while i<= rows:
    j=1
    while j <= i:
        print("*",end="")
        j+=1
    print()
    i+=1    

'''

# Assigement 2

'''rows=5

i=1
while i < rows:
    j= rows - i
    while j > 0:
        print("*",end="")
        j-=1
    print()
    i+=1    '''

# Assigement 3

'''i = 0
while i < 5:
    j = 0
    while j < 5:
        if i == 0 or i == 4 or j == 0 or j == 4:
            print("*", end=" ")
        else:
            print(" ", end=" ")
        j += 1
    print()
    i += 1



'''

# Assigement 4

'''rows=5

i=1
while i <= rows:
    j=1
    while j <= rows- i:
        print("*",end="")
        j+=1
    k=1
    while k <= (2*i-1):
        print("*",end=" ")
        k+=1
    print()    
    i+=1    '''



# Assigement 5

'''rows=5
i=rows
while i >= 1:
    j=1
    while j <= rows- i:
        print("*",end="")
        j+=1
    k=1
    while k <= (2*i-1):
        print("*",end=" ")
        k+=1
    print()    
    i-=1    

'''


# Assigement 6

rows=5

'''i=1
while i <= rows:
    j=1
    while j <= rows- i:
        print("*",end="")
        j+=1
    k=1
    while k <= i:
        print("*",end=" ")
        k+=1
    print()    
    i+=1   '''

print("5" * 2 + "2") 

