# a=int(input("Enter the budget: "))
# b=int(input("Enter the price of the product: "))
# if a>=b:
#     print("congratulations sir you can buy this product")
# if  a>=b:
#     print("how many discount you want sir: ")
# else:
#     c=int(input("Enter you discount: "))
# if a+c>=b:
#     print("you can buy this product after discount")
# else:
#     print("sorry sir your budget is too low")


# a="NitiAayog"
# b="And Quiet Flows The Don"
# c="1234567890"
# d="Make $1000 a day"
# print("e=which elements are alphabet")
# print(a.isalpha())
# print(b.isalpha())
# print(c.isalpha())
# print(d.isalpha())
# print("which elements are alphanumeric")
# print(a.isalnum())
# print(b.isalnum())
# print(c.isalnum())
# print(d.isalnum())
# print("which elements are numeric")
# print(a.isdigit())
# print(b.isdigit())
# print(c.isdigit())
# print(d.isdigit())
# print("which elements are lower case")
# print(a.islower())
# print(b.islower())
# print(c.islower())
# print(d.islower())
# print("which elements are in uppercase")
# print(a.isupper())
# print(b.isupper())
# print(c.isupper())
# print(d.isupper())


# a="Bring It On"
# b="Flanked by spaces on either side"
# c="c:\\Users\\Kanetkar\\Documents"
# print(a.upper())
# print(a.lower())
# print(a.capitalize())
# print(a.title())
# print(a.swapcase())
# print(a.find("I"))
# print(a.find("n"))
# print(a.replace("It","Him"))
# print(c.split("\\"))


# a="Shenanigan"
# print(a[0:2])
# print(a[4:6])
# print(a[2:10])
# print(a[0:6])
# print(a[0:6])
# print(a[0:6])
# print(a[0:6])
# print(a)
# print(a[0]+a[2]+a[4]+a[6]+a[8])
# print(a[0]+a[3]+a[6]+a[9])
# print(a[0]+a[4]+a[8])
# print(a,"Type")
# print(a[0:6]+"Wabbite")

# s="HumptyDumpty"
# print("s=",s)
# print(s.isalpha())
# print(s.isdigit())
# print(s.isalnum())
# print(s.islower())
# print(s.isupper())
# print(s.startswith("Hump"))
# print(s.endswith("Dump"))


# bs=int(input("Enter the number "))
# if bs<1500:
#     hra=bs*10/100
#     da=bs*90/100
# else:
#     hra=500
#     da=bs*98/100
# gs=bs+da+hra
# print("The gross salary is ",gs)


# a=int(input("Enter the precentage of student: "))
# if a>=60:
#     print("first division")
# elif a>=50 and a<=59:
#     print("second division")
# elif a>=40 and a<=50:
#     print("third divison")
# else:
#     print("fail")


# ms=input("Enter the ms: ")
# sex=input("Enter the sex: ")
# age=int(input("Enter the age: "))
# if ms=="u" and sex=="male" and age<=25:
#     print("sucess")
# elif ms=="m" and sex=="female" and age<=35:
#     print("unsuccessed")


# a=int(input("Enter the time: "))
# if a<12 and a>=6:
#     print("morning")
# elif a<=6 and a>=3:
#     print("evening")
# else:
#     print("afternoon")



# a=int(input("enter the number:1= "))
# b=int(input("enter the number:2= "))
# c=input("Enter the operator= ")
# if c=="+":
#     print("the addition of a and b is= ",a+b)
# elif c=="-":
#     print("the substration of a and b is= ",a-b)
# elif c=="*":
#     print("the multiply of a and b is= ",a*b)
# else:
#     print("the division of a and b is= ",a/b)

# a=int(input("Enter the budget: "))
# while(a>150):
#     a=int(input("Enter the budget: "))
#     print("you can buy the apples")
# else:
#     print("you can not buy the apple")


# a=int(input("Enter the value of a: "))
# b=int(input("enter the value of b: "))
# a,b=b,a
# print("the value of a is:",a)
# print("The value of b is:",b)

# import random
# for i in range(5):
#     print(random.randint(10,50))

# temp=int(input("Enter the temperature in fahrenheit:"))
# f=(5/9)*(temp-32)
# print("The tempreture in fahrenheit is:",temp)
# print("The temperature in centigrade is:",f)

# a="NitiAayog"
# b="And Quiet Flows The Don"
# c="1234567890"
# d="Make $1000 a day"
# print("a=",a)
# print("b=",b)
# print("c=",c)
# print("d=",d)
# print(a.isalpha())
# print(a.islower())
# print(a.isupper())
# print(a.isalnum())
# print(b.isalnum())
# print(b.isalpha())
# print(b.isdecimal())
# print(c.isalnum())
# print(c.isalpha())
# print(c.islower())
# print(d.islower())
# print(d.isalnum())

# a=[5,10,15,20]
# for i in a:
#     print(i)

# a = [12,45,7,89,23]
# max=a[0]
# for i in a:
#     if i>max:
#         max=i
# print(max)

# a = [1,2,3,4,5,6,7]
# odd=0
# for i in a:
#     if i%2!=0:
#         odd=odd+1
# print(odd)

# a = [12,45,7,89,23]
# small=a[0]
# for i in a:
#     if i<small:
#         small=i
# print(small)


print("MENU: \n 1.CHECK BALANCE: \n 2.WITHDRAW MONEY: \n 3.DEPOSIT MONEY: \n 4.EXIT:")
total_balance=10000
def check_balance():
    print("Your current balance is: ",total_balance)
def withdraw_money():
    withdraw_amount=int(input("Enter the withdrawl amount: "))
    if withdraw_amount>total_balance:
        print("Iniffucent balance🥲")
    else:
        print("withdrawl successful🤗")
        print("the current balance is: ",total_balance-withdraw_amount)
def deposit_money():
    deposit_amount=float(input("Enter the deposit amount: "))
    print("The total amount after deposit is : ",deposit_amount+total_balance)
def exit():
    print("-----Thank you-----")
while True:
    choice=int(input("Enter the choice: "))
    if choice==1:
        check_balance()
    elif choice==2:
        withdraw_money()
    elif choice==3:
        deposit_money()
    elif choice>=5:
        print("Invalid choice ❌")    
    elif choice==4:
        exit()
        break
    

