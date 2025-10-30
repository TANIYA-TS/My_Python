#if statement
# a=5
# if a>0:
#     print("a is positive")
#
# age=int(input("Enter the age:"))
# if age>=18:
#     print("Eligible for voting")
#
# #if-else statement
# num=int(input("Enter the number:"))
# if num>0:
#     print("Positive number")
# else:
#     print("Negative number")

# if-elif-else statement
# num=int(input("Enter the number:"))
# if num>0:
#     print("Positive number")
# elif num<0:
#     print("Negative number")
# else:
#     print("Zero")
#
# Task
# Name=input("Enter your name:")
# score=int(input("Enter the student score:"))
# if score>95:
#     print("Grade A+")
#     print("Congratulations! High Distinction!")
# elif score>85:
#     print("Grade A")
# elif score>75:
#     print("Grade B")
# elif score>65:
#     print("Grade C")
# else:
#     print("Failed")

# #NESTED IF
# amount=int(input("Enter your total shopping amount:"))
# member=input("Are you a store member?(yes/no):")
# if amount >= 2000:
#     if member == "yes":
#         print("You get a 10% discount")
#     else:
#         print("You get a 5% discount")
# else:
#     print("No discount")


#TYPECASTING
t=(3,6,9)
print(type(t))
l=list(t)
print(type(l))
l[2]=8
print(l)
t=tuple(l)
print(t)

num=22
print(type(num))
num_str=str(num)
print(type(num_str))