# Swapping of 2 variable without using third variable (temp variable )

a=4
b=2


print(f"Value before Swapping :a:{a} b:{b}")

a=a+b
b=a-b
a=a-b

print(f"Value After Swapping :a:{a} b:{b}")


#2.Write a program to check if two variables refer to the same object (use identity operator).


a=2
b=3
if a is b:
    print("Same")
else:
    print("Not same")


# 3 Write a program that takes a list of numbers and filters out all numbers greater than 50 (using membership and logical operators)
       

numbers = [10, 55, 23, 78, 49, 60]
n = int(input("Enter a Number: "))

if n in numbers:
    if n > 50:
        print("Number is in the list and greater than 50")
    else:
        print("Number is in the list but not greater than 50")
else:
    print("Number is not in the list")

