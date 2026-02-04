
# m=lambda x:x**2
# print(m(5))

# #------------
# num1=5
# x="even"if num1%2==0 else "odd"
# print(x)

#-------------
# color="green"

# if color=="green":
#     print("it is green")

# elif color=="red":
#     print("it is red")
# else:
#     print("you entered a color")

#---------
# count=1
# while count<11:
#    print(count*5)
#    count+=1

# #-----------

# for i in range(1,11):
#     print(i*5)

#     #compreshensions:-

#     #one liner pogrammes
#     #very fast 
#     #consumes less memory
#     #readibility of code is good
#     #not good for complex logic

# #-----------
#create a list comperhension of of table 5
# l1=[i*5 for i in range(1,11)]
# print(l1)
#creat a list of all odd numbers form 22 to 45
# l2=[ i for i in range (22,45)if i % 2 !=0  ]
# print(l2)

# str1="Alpelibe Chocolate"
#create alist comprehencesion of all the consonents from str1

# l3=[i for i in str1 if i.lower() not in "aeiou" and i.isalpha()]
# print(l3)
#set comprehension
# s3={i for i in str1 if i.lower() not in "aeiou" and i.isalpha()}
# print(s3)
#creat a compreehension of all the number which are divisible by 5 and 9 in the range of 1 to 100
# l4=[i for i in range(1,101) if i%5==0 and i% 9==0]
# print(l4)
# #dict comepreh
# dict1={key:key**2 for key in range(1,11)}
# print(dict1)
#write a dict compehension with key ass a charecter and its ascii as a value
# str2="!@#$%^&*"
# dict2={i:ord(i) for i in str2}
# print(dict2)
#write a comperehension under a while loop which takes 5 names your frinds and then creates list of there all all initial charecters.
# l6=(i*7 for i in range(1,11))
# for i in l6:
#     print(i)