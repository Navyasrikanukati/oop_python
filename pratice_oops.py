# #write a class with neccessary properties and methods of tringle
# class  Right_angle_tringle:
#     def __init__(self,base,height):
#         self.base=base
#         self.height=height

#     def area_of_rta(self):
#         area =0.5*self.base*self.height
#         print(area)

# rta1=Right_angle_tringle(4,5)
# rta1.area_of_rta()

# rta2=Right_angle_tringle(12,5)
# rta2.area_of_rta()


# #________________________
# #write aclass of car
# class car:
#     def __init__(self,color,model,brand,price):
#         self.color=color
#         self.model=model
#         self.brand=brand
#         self.price=price
#     def car_info(self):
#             print(f"i have a {self.brand} car of model {self.model} of color {self.color}ehich cost me{self.price}Rs. ")
# car1=car('black',2020,'Audi',300000)
# print(car1.car_info())

# ##writ a class called employee.
# class Employee:
#      def __init__(self,name,position,age,salary,email,department):
#           self.name=name
#           self.position=position
#           self.age=age
#           self.salary=salary
#           self.email=email
#           self.department=department
#      def employee_info(self):
#           print(f"my name is{self.name}\n my age is {self.age}\n my salary{self.salary} ")
# #avinash (object 1)        
# e1=Employee('avinash',"softwer engeer",25,2000000,"avinash@gmail.com","cse")
# e1.employee_info()

# #navitha(onject 2)
# e2=Employee("navitha","seneroffic",30,300000,"navi@gmail.com","eee")
# e2.employee_info()

 #write a class for Book use all types of veriable and implement encustion

class Book:
    type= 'education'
    def __init__(self,book_id,book_name,book_price):
        self.book_id = book_id #prv
        self.book_name=book_name #_
        self.book_price=book_price #pro
    def newbook_info(self):
        return f"booktype:{self.book_id}\nbookname:{self.book_name}\nbookpro:{self.book_price}\nType of book: {self.type}"
    


b1 = Book(1,'oloa', 340)

print(b1.newbook_info())
