#Q1 — Mini Calculator

a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
print(a+b)
print(a-b)
print(a*b)
print(a/b)

#Q2 — Percentage Calculator 🔥

chemistry=int(input("Enter the marks in chemistry: "))
physics=int(input("Enter the marks in physics: "))
maths=int(input("Enter the marks in maths: "))
hindi=int(input("Enter the marks in Hindi: "))
english=int(input("Enter the marks in English: "))
total=chemistry+physics+maths+hindi+english
print("The total marks are: ",total)
precentage=(total*100)/500
print("The total precentage is: ",precentage)

# Q3 — Area of Circle

radius1=int(input("Enter the radius1: "))
print("The area is: ",3.14*radius1*radius1)

# Q4 — Kilometer to Meter

km=int(input("Enter the value in KM: "))
print("The value in meters: ",km*1000)

# Q5 — Salary Bonus

salary=int(input("Enter the salary: "))
print("The final salary is:",salary + (salary*10/100) )