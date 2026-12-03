# Q1
def greet(name):
    print("Hello",name)
name=input("Enter the name: ")
greet(name)

# Q2
def cube(num):
    print(num*num*num)
cube(10)

# Q3
def subtract(a, b):
    print("The substration of a and b is :",a-b)
subtract(10,50)

# Q4
def student(name, age):
    print("Name=",name)
    print("Age=",age)
student("kunal",23)

# Q5
def table(num):
    number=num
    for i in range(1,11):
        table=number*i
        print(number,'X',i,'=',table)
table(5)

# Q6
def largest(a, b):
    if a>b:
        print("a is largest ")
    else:
        print("b is largest ")
largest(50,110)

# Q7
def even_odd(num):
    if num%2==0:
        print("The number is even ")
    else:
        print("The number is odd ")
even_odd(11)

# Q8
def percentage(total):
    print(total/100)
percentage(100)

# Q9
print("Customer: Kunal")

def calculate_bill(burger_price,samosa_price,pizza_price):
    total = burger_price + samosa_price + pizza_price
    print("samosa: ",samosa_price)
    print("burger: ",burger_price)
    print("pizza price: ",pizza_price)
    print("Total:👌 ",total)
    print("THANK YOU❤️❤️❤️")
calculate_bill(100,200,400)

# Q10 Simple clculator using function arguments
print("MENU:\n 1.Addition \n 2.Substraction \n 3.Multiplication \n 4.Division \n 5.Modulus \n 6.Exit")
def add(a,b):
    print("The sum of a and b is: ",a+b)
def substract(a,b):
    print("The substract of a and b is: ",a-b)
def multi(a,b):
    print("The multiplication of a and b is: ",a*b)
def div(a,b):
    print("The division is :",a/b)
def modul(a,b):
    print("The modulus is :",a%b)
while True:
    choice=int(input("Enter the choice: "))
    if choice==6:
        print("THANK YOU🤗🤗")
        break
    if choice>=1 and choice<=5:
        a=int(input("Enter the first number A: "))
        b=int(input("Enter the second number B: "))
    if choice==1:
        add(a,b)
    elif choice==2:
        substract(a,b)
    elif choice==3:
        multi(a,b)
    elif choice==4:
        if b==0:
            print("Can not devide by Zero🥲")
        else:
            div(a,b)
    elif choice==5:
        modul(a,b)  
    else:
        print("INVALID CHOICE❌😒")