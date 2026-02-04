# What is abstraction ?
    # Abstraction = Showing what an object can do, 
    # not how it does it.
    # 
    # 
    # Why Abstraction matters ?
        # Reduce Complexity
        # Write Loosely-Coupled Code
        # Swap Implementations easily
        # Enforce Structure in largeb systems
        # Make code easier to test and debug.

# from abc import ABC, abstractmethod
# from math import pi

# class Circle(ABC):   # Abstract Class
    
#     @abstractmethod
#     def area(self):
#         pass

#     @abstractmethod
#     def perimeter(self):
#         pass

# class Sphere(Circle):
#     def __init__(self, radius):
#         super().__init__()
#         self.radius = radius
#     def volume(self):
#         return (1.333 * pi * (self.radius**3))
    
#     def area(self):
#         return pi * (self.radius ** 2)
    
#     def perimeter(self):
#         return 2 * pi * self.radius 
    

# s1 = Sphere(5)
# print(s1.area())
# print(s1.perimeter())
# print(s1.volume())


#-----------------------------------------------------
from abc import ABC, abstractmethod
import time
import datetime

class NotificationService(ABC):
    def __init__(self, sender:str, message_body:str, time:str):
        self.sender = sender
        self.message_body = message_body
        self.time = time

    @abstractmethod
    def send(self):
        pass



class Email_Notification_Service(NotificationService):
    def __init__(self, sender, message_body, time, reciever_email):
        super().__init__(sender, message_body, time)
        self.sender = sender
        self.message_body = message_body
        self.time = time
        self.reciever_email = reciever_email

    def send(self):
        print("Email is being sent...")
        time.sleep(3)
        print("Email has been sent.")



# em1 = Email_Notification_Service('amulya@gmail.com','Please Visit our Brand new Store.', datetime.datetime.now(), 'swathi@gmail.com')
# em1.send()


class Message_Notification_service(NotificationService):
    def __init__(self, sender, message_body, time, reciever_phone_no):
        super().__init__(sender, message_body, time)
        self.sender= sender
        self.message_body = message_body
        self.time = time
        self.reciever_phon_no = reciever_phone_no
    
    def send(self):
        print("Message is being sent...")
        time.sleep(3)
        print("Message has been sent")


mn1 = Message_Notification_service('989898989', 'Come to Miriyalguda', datetime.datetime.now(), '6767676767')
mn1.send()

class Xyz:
    def __init__(self):
        self.__a = []
        self.__b = set()
        self.__c =  {}

    def __append_to_a(self, value:int):
        if value:
            self.__a.append(value)

    def __add_to_b(self, value:float):
        if value:
            self.__b.add(value)

    def __update_to_c(self, key_value:dict):
        if key_value:
            self.c.update(key_value)


    def add_element(self, data:any):
        if isinstance(data, int):
            self.__append_to_a(data)
        
        elif isinstance(data, float):
            self.__add_to_b(data)

        elif isinstance(data, dict):
            self.__update_to_c(data)

        else:
            raise ValueError("We take only Int, Float and dicts")
        

    @property
    def a(self):
        return self.__a
    
    @property
    def b(self):
        return self.__b

    @property
    def c(self):
        return self.__c

    def get_a_b_c(self):
        return f"{self.__a}\n{self.__b}\n{self.__c}"
    
    def add_multiple_elements(self, dataset:list):
        for i in dataset:
            # if isinstance(i, int):
            #     self.__append_to_a(i)
            # elif isinstance(i, float):
            #     self.__add_to_b(i)
            # elif isinstance(i, dict):
            #     self.__update_to_c(i)

            # else:
            #     pass
            self.add_element(i)


obj1 = Xyz()

# obj1.__append_to_a(4)
# print(obj1.a)

# obj1.add_to_b(100)
# print(obj1._b)

# obj1.update_to_c({1:1})
# print(obj1.c)


# obj1.add_element(5)
# obj1.add_element(5.5)
# obj1.add_element({2:4})


# print(obj1.a)
# print(obj1._b)
# print(obj1.c)


obj1.add_element(2)
obj1.add_element(4.4)
obj1.add_element({3:9})


obj1.add_multiple_elements([12, 33.2, 0, 67.54, -10, -90.000, {'App':'App', 'Key':'Key'}])

print(obj1.get_a_b_c())


#
#write a class where you impument encapulation,accessors and modifiers
# write a class wher you implement inhertantion
# abstaction encapsulation and accessors and modifies 
from abc import abc,abstractmethod
class Game(abc):

    def __init__(self,greeting):
        self.greeting=greeting
        self.add_game_type={}
        
    def gree_player(self);
        return f'welcome to gaming world..'
    def add_game_type(self,game_type:str):
        if game_type and game_type not in self.game_types.keys():
            self.game_types.update({game_type: None})
    def add_no_of_players(self,game_type,no_of_players:int):
        if game_type in self.game_types.keys():
            self.game_types[game_type]=no_of_players
        else:
       
         self.game_types[game_type]=no_of_players
  
    @abstractmethod
    def game_info(self):
        pass
class Badminton(Game):
    def __init__(self, greeting,origin):
        super().__init__(greeting)
        self.greeting=greeting
        self.origin=origin
    def game_info(self):
        



















class Student:
    def __init__(self, name, marks):
        self.__name = name      # private variable
        self.__marks = marks    # private variable

    # Accessor (Getter)
    def get_marks(self):
        return self.__marks

    # Modifier (Setter)
    def set_marks(self, new_marks):
        if new_marks >= 0:
            self.__marks = new_marks
        else:
            print("Invalid marks")

s1 = Student("Navya", 85)

print(s1.get_marks())   # Accessing using getter
s1.set_marks(90)        # Modifying using setter
print(s1.get_marks())


class school(abc):
    def __inti__(self,greeting):
        self.__greeting=greeting
        self.game_type=[]
    def gree_play(self):
        return f"welcome to gameing world.."
    def add_game_type(self,game_type:str):
        if game_type and game_type not in self.game_type
        self.game_type.append(game_type)
    def add_no_of_players(self,game)
        