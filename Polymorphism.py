# #create a class calles empoyee
# #create classes claled admi,manger,lead,intrn
# #inhertie employee into adimin,manger,lead,intern
# #and perform method overriding polymorphism


# class Employee:
#     def emp_info(self):
#         return"hi lam an employee of company"
# class Admin(Employee):
#         def emp_info(self):
#             return"hi iam an admin of company"
# class Manger(Employee):
#         def emp_info(self):
#             return"hi iam manger of company"
# class Lead(Employee):
#         def emp_info(self):    
#             return"hi iamm an lead"
# class Intern(Employee):
#         def emp_info(self):
#             return"hi iam an intern of company"
            
# employee_1=Employee()
# admin_1=Admin() 
# manger_1=Manger()
# lead_1=Lead()
# intern_1=Intern()           
# staff=[employee_1,manger_1,lead_1,admin_1,intern_1]
# for s in staff:
#     print(s.emp_info())
#method overlodading:-
# class Math:
#     def add(num1,num2):
#         return num1+num2
    
#     def add(num1,num2,num3):
#         return num1+num2+num3
# x=Math()
# print(x.add(2,4,3))
# class Maths:
#     def add(self,num1,num2,num3=0):
#         return num1+num2+num3
# x=Maths()
# print(x.add(2,3))
# print(x.add(2,3,4))
# class String_ops:
#     def concate(self,x:str,y:str,z=""):
#         return x + y + z
# obj1=String_ops()
# print(obj1.concate("ram "," sitha "," jai"))


#write a class with method overloding of application
# class Job:
#     def applicants(self,*args):
#         for applicants in args:
#             print(applicants)
# j1=Job()
# j1.applicants("navya","sri","bunny","pandu","amrutha")


# class Maths:
#     def multiply(self,*args:int):
#         product=1
#         for num in args:
#             product=product*num
#         return product
# m1=Maths()
# print(m1.multiply(1,2,3,4,5,6,7,8))

#write a class with method which takes variable
# length key word arguments when key is studentname
# and value is marks.
# this method will return all the passed studentd list in decscending order. 
#ceiteria to be passed 40 or above 40 marks.
# note:marks should not be more than 100.
#
# class timepass:
#     def get_passed_students_desceending_order_list(self,**kwargs):
#         passed_students=[]
#         for key,value in kwargs.items():
#             if value >=40:
#                 passed_students.append(key)
#             else:
#                 passed_students.sort(reverse=True)
#                 return passed_students
# t1=timepass()
# sudents={'navya':23,"bunny":40,"sri":37,"gatywu":28,"fyioop":53}
# print(t1.get_passed_students_desceending_order_list(**sudents))
# class timepass:
#     def get_passed_students_desceending_order_list(self, **kwargs):
#         passed_students = []

#         for key, value in kwargs.items():
#             if value >= 40:
#                 passed_students.append(key)
#         else:
#                 passed_students.sort(reverse=True)
#                 return passed_students


# t1 = timepass()

# students = {
#     'navya': 23,
#     "bunny": 40,
#     "sri": 37,
#     "gatywu": 28,
#     "fyioop": 53
# }

# print(t1.get_passed_students_desceending_order_list(**students))


# def multiply(x,y):
#     return x*y
# o1=multiply(2,3)
# print(o1)
# o2=multiply("hi",3)
# print(o2)

#polymorphosm with abstract base classes
# from abc import ABC, abstractmethod
# from math import pi
# class shape(ABC):

#     @abstractmethod
#     def area(self):
#         pass

# class Rectagle(shape):
#     def __init__(self,length:float,width:float):
#         self.length=length
#         self.width=width

#     def area(self):
#         return self.length*self.width
# class Circle(shape):
#     def __init__(self,radius:float):
#         self.radius=radius
#     def area(self):
#         return pi *(self.radius ** 2)    
    
# r1=Rectagle(5,3)
# print(r1.area())

# c1=Circle(5)
# print(c1.area())

# class Animal:
#     def speak(self):
#         print("animal do speak")
# class Dog:
#     def speak(self):
#         print("Dog Barks")
# class Cat:
#     def speak(self):
#         print("cat barks")        
# Cat().speak()
# Dog().speak()
# Animal().speak()
# class Animal:
#     def speak(self):
#         print("animal do speak")
# class Dog(Animal):
#     def speak(self):
#         print("Dog Barks")
# class Cat(Animal):
#     def speak(self):
#         print("cat barks")   
# Cat().speak()
# Dog().speak()
# Animal().speak()
class Animal:
    def speak(self):
        print("animal do speak")
class Dog:
    def speak(self):
        print("Dog Barks")
class Cat:
    def speak(self):
        print("cat barks")   
def make_sound(entity):
        entity.speak()
make_sound(Animal())
make_sound(Cat())
make_sound(Dog())