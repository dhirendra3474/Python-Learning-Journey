# # Student Result Management System

# def show_total():
#         print("Maths= ",maths)
#         print("English= ",english)
#         print("Science= ",science)
# def calculate_total():
#         print("The total numbers are: ",maths+english+science)
# def calculate_percentage():
#         percentage = (total / 300) * 100
#         print(percentage)
# def check_result():
#         percentage = (total / 300) * 100
#         if percentage>=45:
#             print("Pass")
#         else:
#             print("fail")
# maths=55
# english=75
# science=65
# while True:
#     menu="MENU: \n 1.Check marks \n 2.Calculate Total \n 3.calculate precentage \n 4.Check result \n 5.Exit"
#     print(menu)
#     choice=int(input("Enter the choice: ")) 
#     if choice==5:
#         print("Thank you 🤗")
#         break
#     total=maths+english+science
#     if choice==1:
#         show_total()
#     elif choice==2:
#         calculate_total()
#     elif choice==3:
#         calculate_percentage()
#     elif choice==4:
#         check_result()
#     else:
#          print("Invalid choice ")
   
# # Bank Account System
# def check_balance():
#     print("The total Balance is: ",total)
# def deposit():
#     deposit=int(input("Enter the deposit amount: "))
#     print("The total amount is : ",total+deposit)
# def withdraw():
#     withdraw=int(input("Enter the withdrawl amount: "))
#     if withdraw>total:
#         print("Inufficiant Balance❌")
#     else:
#         print("withdrawl Successful🥳 ")    
#         print("The total amount is: ",total-withdraw)
# total=50000
# print("MENU: \n 1.Check Balance \n 2.Deposit \n 3.withdraw \n 4.Exit ")
# while True:
#     choice=int(input("Enter the choice: "))
#     if choice==1:
#         check_balance()
#     elif choice==2:
#         deposit()
#     elif choice==3:
#         withdraw()
#     elif choice==4:
#         print("Thank you🤗")
#         break
#     else:
#         print("Invalid choice😒")


# # simple login system using function
# def check_username():
#     if username=="kunal mishra" and passward==1234:
#         print("login Successful🤓")
#     else:
#         print("Invalid username or passward😒")
# attempt=0
# while attempt<3:
#     attempt=attempt+1
#     username=input("Enter the username: ")
#     passward=int(input("Enter the passward: "))
#     check_username()
# if attempt==3:
#     print("Account locked😒")


