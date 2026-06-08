#Practice question : Write a program that takes two numbers and prints their sum,difference,and product . And wheather the first number is greater than the second 
a=float(input("Enter the First Number:"))
b=float(input("Enter the Second Number:"))
sum = a+b
difference = a-b
product = a*b
isGreater=a>b

print("The sum of a and b is : ",sum)
print("The difference of a and b is : ",difference)
print("The product of a and b is : ",product)

print("Is the first number greater than second? :",isGreater)
