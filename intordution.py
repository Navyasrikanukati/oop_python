#OBJECT ORIENTED PRGRAMMING:-
#modeling real world concepets using object and class
#organizing code so its 
   ##### Different programing paradigms:-
              #1)procedural programing paradigm
              #2)functional programming paradigm
              #3)object oriented progrmming paradigm
              #4)modular progrmming paradigm
# write a programes for area of circle and circuference of circle 
 #formulae area of circle -->pi*r**2
# formula circumference of circle --->2*pi*r

##########################procedual way:-##########################33
#from math import pi
# r=eval(input('enter a radius of circle: '))
# #print(pi)
# area_of_circle=pi*(r**2)
# print(area_of_circle)


# circumference_of_circle=2*pi*r
# print(f'circumference of circle:{circumference_of_circle}')
# # find odd numbers form the lidt
# list_of_nums=[2,4,7,10,30]
# for i in list_of_nums:
#     if i %2!=0:
#         print(i)
#         break
#     else:
#         pass



    # disadvantages of pricedual programming:_
    #




    ##################functional programming paradigm#######################3
             
# write a programes for area of circle and circuference of circle 
 #formulae area of circle -->pi*r**2
# formula circumference of circle --->2*pi*r


# def area_of_cicle(r):
#     area=pi*(r**2)
#     print(area)

# def circumference_of_cicle(r):
#     circumference=2*pi*r
#     print(circumference)

# def get_odd_number(collection:list):
#     for i in collection:
#         if i%2!=0:
#             print(i)
#             break
#         else:
#             pass

# area_of_cicle(5)
# circumference_of_cicle(5)
# get_odd_number([12,24,67,90,100])
# area_of_cicle(14)


#disavtage of functional programming:-
#1)steep learning curve
#2)performance overhead
#3)difficult debugging
#4)hard to model real world scenarios
#5)not always practical for large,real time application



###########3object oriented progrmming paradigm################

# everthing in the world either tangible or intagitle is object.mro
# cicrle--->object
# person,tree,song,story,novel,there are object# Write a program to get the area of circle.
# Write a program to get the circumference of circle.
# write a program to get the first odd number from list.


# ------------------PROCEDURAL-------------------

#Circle Area Formula:-  Pi * (radius ** 2)

# from  math import pi

# radius = eval(input("Enter radius of circle: "))
# area = pi * (radius ** 2)
# print(f"Area of Circle whose radius is {radius}: {area}")



# # Circle Circumference Formula: 2* pi * radius

# circumference = 2 * pi * radius
# print(f"Circumference of Circle whose radius is {radius}: {circumference}")



# l1 = [12, 22, 46, 77, 90, 55, 100, 101]

# for i in l1:
#     if i % 2 != 0:
#         print(i)
#         break
#     else:
#         pass



#---------------------FUNCTIONAL----------------------
# from math import pi

# def area_of_circle(radius:int):
#     area = pi * (radius ** 2)
#     return area

# def circumference_of_circle(radius:int):
#     circumference = 2 * pi * radius
#     return circumference

# def get_first_odd_from_list(l1:list):
#     for i in l1:
#         if i % 2 != 0:
#             return i
#             break
#         else:
#             pass

# a1 = area_of_circle(5)
# print(a1)

# c1 = circumference_of_circle(10)
# print(c1)

# odd1 = get_first_odd_from_list([12, 66, 90, 45, 22, 100, 780])
# print(odd1)



#-----------------Object Oriented--------------------

#body of a class contains construtor and methods and veriables
  # constructor is also a method(function)
   #when function is written inside a class we call method
from math import pi

class Circle:    # Class Header
    def __init__(self, radius):    # Constructor / magic method / intializer / dunder /  special method
        self.radius = radius       # Intialization of property / data / attribute / argument / parameter
    
    def area_of_circle(self):
        area = pi * (self.radius ** 2)
        return area
    
    def circumference_of_circle(self):
        circumference = 2 * pi * self.radius
        return circumference
   
   
c1=Circle(5)
c1.area_of_circle()
c1.circumference_of_circle()

c2=Circle(10)
c2.area_of_circle()
c2.circumference_of_circle()

c1 = Circle(5)
print(c1.area_of_circle())

print(c1.circumference_of_circle())

{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "Statement1",
      "Effect": "Allow",
      "Principal": "*",
      "Action": [
        "s3:GetObject"
      ],
      "Resource": "arn:aws:s3:::acs-aws-sessions-s3-service-first-bucket"
    }
  ]
}
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ListObjectsInBucket",
      "Effect": "Allow",
      "Action": ["s3:ListBucket"],
      "Resource": ["arn:aws:s3:::your-bucket-name"]
    },
    {
      "Sid": "AllObjectActions",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject"
      ],
      "Resource": ["arn:aws:s3:::your-bucket-name/*"]
    }
  ]
}
# OOP:- Object Oriented Programming
# OOP it programs everything which is 
# tangible and intangibe.

# OOP brings reusibility in code base

# OOP fundamental building blocks are classes.

# Classes are combination of variables and methods.







#--------------------------------------------------------------

# Object:-  Handbag
    # material, color, partitions, size, shape, brand, price, 

    # total_capacity in cum
    # detailed_info
    # total_taxes

#--------------------------------

# Object :- Person


# class Person:
#     def __init__(self, name:str, age:int, weight:eval, height:eval, gender:bool):
#         self.name = name
#         self.age = age
#         self.weight = weight
#         self.height = height
#         self.gender = gender
#     def bmi(self):
#         my_bmi = self.weight / (self.height ** 2)
#         return my_bmi
    
#     def personal_info(self):
#         return f"Hello, My name is {self.name} my bmi is {self.bmi()}"
    

# p1 = Person("Zarin", 45, 78, 1.23, 1)
# print(p1.bmi())
# print(p1.personal_info())


# p2 = Person(age=34, name="Shalini", height=0.987, weight=88,  gender=1)
# print(p2.personal_info())



class Bank_account:
    bank = "SBI"                      # Class Variable

    def __init__(self, balance):      # Constructor
        self.balance = balance        # instance variable

    def deposit(self, amount:eval):   # Instance Method
        if amount <= 0:
            raise ValueError("Negative amount is not permisible")
        else:
            self.balance += amount

        return self.balance
    
    def withdrawl(self, amount:eval):  # Instance Method
        if amount <= 0:
            raise ValueError("Negative amount is not permissible")
        else:
            self.balance -= amount
        return self.balance
    
    @staticmethod
    def greet(name):
        return f"Welcome to our bank Mrs/ Mr {name}"
    



b1 = Bank_account(5000)

print(b1.deposit(1000))
print(b1.withdrawl(2500))

print(b1.balance)
print(b1.greet("Koma"))
