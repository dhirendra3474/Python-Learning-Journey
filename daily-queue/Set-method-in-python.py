# # Add "Mango" and print the set
# fruits = {"Apple", "Banana"}
# fruits.add("mango")
# print(fruits)

# # Add 40 and print the set
# numbers = {10,20,30}
# numbers.add(40)
# print(numbers)

# # Remove "Blue" and print 
# colors = {"Red","Blue","Green"}
# colors.remove("Red")
# print(colors)

# # Discard 100 and print
# numbers = {10,20,30}
# numbers.discard(10)
# print(numbers)

# # Clear the set.
# a = {1,2,3,4}
# a.clear()
# print(a)

# # Print the union.
# a = {1,2,3}
# b = {3,4,5}
# print(a.union(b))

# # Print the intersection.
# a = {1,2,3}
# b = {3,4,5}
# print(a.intersection(b))

# # Print:
# # Union
# # Intersection
# python_students = {"Kunal","Rahul","Aman"}
# sql_students = {"Rahul","Aman","Riya"}
# print(python_students.union(sql_students))
# print(python_students.intersection(sql_students))

# # Check whether A is a subset of B.
# a = {10,20}
# b = {10,20,30,40}
# print(a.issubset(b))

# # Check whether B is a superset of A.
# a = {10,20}
# b = {10,20,30,40}
# print(a.issuperset(b))


# # College Club Management System
# science_club = {"Kunal","Rahul","Aman"}
# sports_club = {"Rahul","Aman","Riya"}

# print("-----------CLUB REPORT------------")
# print(f"Science Club:  \n{science_club}")
# print(f"Sports Club:  \n{sports_club}")
# print("Total unique set:  \n",science_club.union(sports_club))
# print("Students in boths club: \n",science_club.intersection(sports_club))
# print("Is science club is a sport club: \n",science_club.issubset(sports_club))
# print("Is Sports Club a superset of Science Club? \n",sports_club.issuperset(science_club))
# print("---------------THANK YOU----------------")