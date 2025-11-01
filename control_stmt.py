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


# #TYPECASTING
# t=(3,6,9)
# print(type(t))
# l=list(t)
# print(type(l))
# l[2]=8
# print(l)
# t=tuple(l)
# print(t)
#
# num=22
# print(type(num))
# num_str=str(num)
# print(type(num_str))

#LOOPING STATEMENT

#FOR LOOP
# l=[1,3,"list",3.14]
# for i in l:
#     print(i)

# t=(2,4,8,"hii")
# for i in t:
#     print(i)

# for c in "hello":
#     print(c)

# p="loop"
# for i in p:
#     print(i)

# d={"name":"Ammu","age":18}
# for i in d:
#     print(i)
#     print(d[i])

# o={"institution":"oneteam","place":"Kochi"}
# for i in o.values():
#     print(i)
# for i in o.items():
#     print

#WHILE LOOP
# i=1
# while i<=4:
#     print(i)
#     i+=1
#
# a=6
# b=3
# while a>=b:
#     print(b)
#     b+=1
# print("Out of loop")
#
# #sum
# total=0
# num=1
# while num<=5:
#     print(num)
#     total+=num
#     num+=1
# print("Total=",total)

#RANGE
# a=range(5)
# print(a)
# for i in a:
#     print(i)
#
# r=range(0,8,2)
# for i in r:
#     print(i)
#
# #even sum-for
# total=0
# for i in range(0,11,2):
#     print(i)
#     total+=i
# print("Total=",total)
#
# #odd sum-for
# tot=0
# for i in range(1,11,2):
#     print(i)
#     tot+=i
# print("Total=",tot)

#JUMP STATEMENT
#BREAK statement