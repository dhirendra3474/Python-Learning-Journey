# #student Grade program using Function
# def grade():
#     if marks>=90:
#         print("The student is in grade A🤓")
#     elif marks>=60:
#         print("The student is in grade B🥹")
#     else:
#         print("The student is Failed😒")
# marks=int(input("Enter the marks: "))
# grade()

# # Q1
# # Create a function named greet()
# # that prints:
# # Hello Kunal
# def greet():
#     print("Kunal")
# greet()

# # Q2
# # Create a function named show_age()
# # that prints:
# # I am 20 years old
# def show_age():
#     print('I am 20 years old')
# show_age()

# # Q3
# # Create a function named square(num)
# # that takes a number and prints its square
# # Example:
# # square(5)
# # Output:
# # 25
# def square(num):
#     print(num**2)
# num=int(input("Enter the number: "))
# square(num)

# # Q4
# # Create a function named cube(num)
# # that takes a number and prints its cube
# # Example:
# # cube(3)
# # Output:
# # 27
# def cube(num):
#     print(num**2*num)
# num=int(input("Enter the number: "))
# cube(num)

# # Q5
# # Create a function named add(a, b)
# # that takes two numbers and prints their sum
# # Example:
# # add(10, 20)
# # Output:
# # 30
# def add(a,b):
#     num=a+b
#     print(num)
# a=40
# b=30
# add(a,b)

# # Q6
# # Create a function named table(num)
# # that prints the multiplication table of a number
# # Example:
# # table(5)
# # Output:
# # 5 x 1 = 5
# # 5 x 2 = 10
# # ...
# # 5 x 10 = 50
# def table(table):
#     num=5
#     for i in range(1,11):
#         table=(num*i)
#         print(num,'X',i,'=',table)
# table(table)

# # Q7
# # Create a function named even_odd(num)
# # that prints:
# # "Even" if the number is even
# # "Odd" if the number is odd
# # Example:
# # even_odd(8)
# # Output:
# # Even
# # even_odd(7)
# # Output:
# # Odd
# def even_odd(num):
#     if num%2==0:
#         print("Even")
#     else:
#         print("Odd")
# num=float(input("Enter the number: "))
# even_odd(num)

# # Q8
# # Create a function named print_numbers()
# # that prints numbers from 1 to 10 using a loop
# def print_numbers():
#     for i in range(1,11):
#         print(i)
# print_numbers()

# # Q9
# # Create a function named sum_1_to_20()
# # that prints the sum of numbers from 1 to 20
# def sum_1_to_20():
#     total=0
#     for i in range(1,21):
#         total=total+i
#     print(total)
# sum_1_to_20()

# # Q10
# # Create a function named count_even()
# # that counts how many even numbers are between 1 and 50
# # and prints the count
# def count_even():
#     count=0
#     for i in range(1,51):
#         if i%2==0:
#             count=count+1
#     print(count)
# count_even()

# # Simple Calculator using Functions

# def sum(a,b):
#     print("The addition of a and b is: ",a+b)
# def minus(a,b):
#     print("The minus of a and b is: ",a-b)
# def multiply(a,b):
#     print("The multiply of a and b is :",a*b)
# def div(a,b):
#     print("The division of a and b is: ",a/b)
# print("MENU:\n 1.sum:\n 2.minus:\n 3.multiply:\n 4.divivon: ")
# choice=int(input("Enter the choice: "))
# a=int(input("Enter the value of A: "))
# b=int(input("Enter the value of B: "))
# if choice==1:
#     sum(a,b)
# elif choice==2:
#     minus(a,b)
# elif choice==3:
#     multiply(a,b)
# else:
#     div(a,b)
# print("Thank you for using my calculator🤓")

# Student Result Management System

def show_total():
        print("Maths= ",maths)
        print("English= ",english)
        print("Science= ",science)
def calculate_total():
        print("The total numbers are: ",maths+english+science)
def calculate_percentage():
        percentage = (total / 300) * 100
        print(percentage)
def check_result():
        percentage = (total / 300) * 100
        if percentage>=45:
            print("Pass")
        else:
            print("fail")
maths=55
english=75
science=65
while True:
    menu="MENU: \n 1.Check marks \n 2.Calculate Total \n 3.calculate precentage \n 4.Check result \n 5.Exit"
    print(menu)
    choice=int(input("Enter the choice: ")) 
    if choice==5:
        print("Thank you 🤗")
        break
    total=maths+english+science
    if choice==1:
        show_total()
    elif choice==2:
        calculate_total()
    elif choice==3:
        calculate_percentage()
    elif choice==4:
        check_result()
    else:
         print("Invalid choice ")
   
