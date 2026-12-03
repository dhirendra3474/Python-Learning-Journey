# Q1 - Check Whether a Number is Positive or Negative

a=float(input("Enter the number: "))
if a<0:
    print("The number is negative ")
else:
    print("The number is positive ")

# Q2 - Check Whether a Person Can Vote or Not

age=int(input("Enter the age: "))
if age<18:
    print("Can not vote")
else:
    print("can vote")

# Q3 - Check Which Number is Greater Between Two Numbers

a=int(input('Enter the number"a": '))
b=int(input('Enter the number"b": '))
if a>b:
    print("a is greater ")
else:
    print("b is greater")

# Q4 - Check Whether a Number is Even or Odd

a=int(input("Enter the number: "))
if a%2==0:
    print("The number is even ")
else:
    print("The number is odd ")

# Q5 - Check Whether a Student Passed or Failed (Pass Marks = 33)

marks=int(input("Enter the marks: "))
if marks>=33:
    print("pass")
else:
    print("Fail")

# Q6 - Check Whether a Person is Eligible for Driving License (Age >= 18)

age=int(input("Enter the age: "))
if age>=18:
    print("You are eligible for driving license")
else:
    print("You are illigible")

# Q7 - Find the Largest Among Three Numbers

a=int(input('Enter the first number "a" :'))
b=int(input('Enter the second number "b" :'))
c=int(input('Enter the third number "c" :'))
if a>b and a>c:
    print("a id greater ")
elif b>a and b>c:
    print("b is greater ")
else:
    print("c is greater ")

# Q8 - Check Whether a Number is Divisible by 5

a=int(input("Enter the number: "))
if a%5==0:
    print("The number is divisible by 5")
else:
    print("The number is not devideable by 5")

# Q9 - Check Whether a Number is Divisible by Both 3 and 5

a=int(input("Enter the number: "))
if a%5==0 and a%3==0:
    print("The number is divided both 5 and 3")
else:
    print("The number is not divided ")

# Q10 - Grade Calculator
# Marks >= 90 → A
# Marks >= 75 → B
# Marks >= 60 → C
# Otherwise → Fail

marks=int(input("Enter the marks: "))
if marks>=90:
    print("The grade is A")
elif marks>=75:
    print("The grade is B")
elif marks>=60:
    print("The grade is C")
else:
    print("Fail")

#Q11 - Check Whether a Year is Leap Year or Not

year=int(input("Enter the year: "))
if year%4==0:
    print("The year is leap year ")
else:
    print("Not a leap year ")

# Q12 - Find the Smallest Among Three Numbers

a=int(input('Enter the first number"A": '))
b=int(input('Enter the second number"B": '))
c=int(input('Enter the third number"C": '))
if a<b and a<c:
    print("A is smaller ")
elif b<a and b<c:
    print("B is smaller ")
else:
    print("C is smaller ")

# Q13 - Check Whether a Number is Positive, Negative or Zero

a=int(input("Enter the number: "))
if a>0:
    print("The number is positive ")
elif a<0:
    print("The number is negative ")
else:
    print("The number is zero ")

# Q14 - Simple Login System
# Username = "kunal"
# Password = "1234"

username=input("Enter the username: ")
passward=int(input("Enter the passward: "))
if username=="kunal" and passward==1234:
    print("Login successfully ")
else:
    print("unknown user ")

# Q15 - ATM Withdrawal
# Balance = 5000
# User enters amount
# Check if withdrawal is possible

total=5000
amount=float(input("Enter the withdrawal amount: "))
if amount<=5000:
    print("waithdrawal is possible ")
else:
    print("The balance is too low ")
