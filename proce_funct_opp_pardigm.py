#write a programe  to get the area of circle.
#write a program to get the circumference of circle.
#write a programe to get the first odd number from list.
#---------------------------procedural---------------------
#circle area formuula :-pi*(radius**2)
# from math import pi
# # radius=eval(input("enter the raduse of circle: "))
# # area =pi*(radius**2)
# # # print(f"area of circle whose radius is {radius}:{area:.2f5} ")
# # ###circle circumference formula :2*pi*radius
# # circumference=2*pi*radius
# # print(f"circumference of circle whose radiuse is {radius}:{circumference}")
# ###########
# l1=[12,33,44,55,66,77,78,99,200]
# # for i in l1:
# #     if i % 2!=0:
# #         print(i)
# #         break
# #     else:
# #         pass

# ###############################################################################3
# # ################################functional##################################333333333
# from  math import pi
# def area_of_circle(radius:int):
#     area =pi*(radius**2)
#     return area    

# def area_of_circumferance(radius:int):
#     area_c=2*pi*radius
#     return area_c

# def get__from_odd_from_list(li:list):
#     for i in l1:
#         if i%2!=0:
#             return i
#             break
#         else:
#             pass
# a1=area_of_circle(5)
# print(a1)

# c1=area_of_circumferance(5)
# print(c1)
# odd1=get__from_odd_from_list([22,33,44,55,66,77,88,])
# print(odd1)
#################################################################################333333
######################object oriented#####################################333
###################################################################3333

from math import pi
class circle:  ##class header
    def __init__(self, radius): # consturctor /magic method/initializer/dunder/special method 
        self.radius =radius ##intializion of property /data/ attritbute/argument/parameter
    def area_of_circle(self):
        area=pi*(self.radius**2)
        return area
    def area_of_circumference_of_circle(self):
        c1=2*pi*self.radius
        return c1
    

c2=circle(5)
print(c2.area_of_circle())
print(c2.area_of_circumference_of_circle())