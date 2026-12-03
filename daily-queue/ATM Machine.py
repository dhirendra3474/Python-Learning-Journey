total=5000
print("Menu: ")

print("1.Check balance:\n 2.Deposit money:\n 3.Withdraw money: \n 4.Exit: ")
while True:
    choice=int(input("Enter the choice: "))
    if choice==1:
        print("The total amount is: ",total)
    elif choice==2:
        deposit=int(input("Enter the amount to Deposit: "))
        total = total+deposit
        print("The total amount is: ",total)
    elif choice==3:
        withdrawl=int(input("Enter the amount to withdrawl: "))
        if withdrawl>total:
            print("Inufficient Balance😒")
        elif withdrawl<=total:
            print("Withdrawl successful🤓")
            total=total-withdrawl
            print("The total amount after withdral is: ",total)
    elif choice==4:
            print("Thank you👍")
            break
    else:
        print("Invalid choice ")
        
        
        
