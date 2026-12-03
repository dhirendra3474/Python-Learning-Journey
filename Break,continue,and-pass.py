# Print numbers from 1 to 20.
# Stop the loop when the number becomes 12.

for i in range(1,21):
    print(i)
    if i==12:
        break

# Print numbers from 1 to 15.
# Skip the number 7.

for i in range(1,16):
    if i==7:
        continue
    print(i)

# Print numbers from 1 to 50.
# Stop the loop when the number becomes 25
i=1
while i<=50:
    print(i)
    i=i+1
    if i==25:
        break

# Print only odd numbers from 1 to 20.
# Skip all even numbers using continue.
i=0
while i<=19:
    i=i+1
    if i%2==0:
        continue
    print(i)

# Print numbers from 1 to 30 that are divisible by 3.
# Skip all other numbers using continue.
for i in range(1,31):
    if i%3!=0:
        continue
    print(i)

# Print numbers from 1 to 40.
# Skip all even numbers.
# Stop the loop when the number becomes 31.

i=1
while i<=40:
    i=i+1
    if i==31:
        break
    if i%2==0:
        continue
    print(i)

# Print numbers from 100 to 1 in reverse order.
# Stop when the number becomes 75.
for i in range(100,0,-1):
    print(i)
    if i==75:
        break
    i=i+1

# Print numbers from 1 to 50.
# Skip all numbers that are divisible by 5.
i=1
while i<=50:
    if i%5==0:
        i=i+1
        continue
    print(i)

# Q1 (For + Break)
# Print numbers from 1 to 100. Stop when number becomes 37.

for i in range(1,100):
    if i==37:
        break
    print(i)

# Q2 (While + Continue)
# Print numbers from 1 to 30. Skip all numbers divisible by 4.

i=1
while i<=30:
    i=i+1
    if i%4==0:
        continue
    print(i)

# Q3 (For + Continue)
# Print only odd numbers from 1 to 50.

for i in range(1,50):
    if i%2==0:
        continue
    print(i)

# Q4 (While + Break)
# Print numbers from 50 to 1. Stop when number becomes 25.

i=50
while i>=1:
    i=i-1
    if i==25:
        break
    print(i)

# Q5 (For + Break + Continue)
# Print numbers from 1 to 40.

for i in range(1,41):
    print(i)

