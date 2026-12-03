import random
num=random.randint(100000,999999)
print("Your otp is:",num)
attempt=0
while attempt<3:
    a=int(input("Enter the OTP: "))
    if num==a:
        print("OTP verified successfully✔️")
        break
    else:
        attempt=attempt+1
        print("OTP verification failed❌")
if attempt==3:
    print("Account Locked 🔏 ")