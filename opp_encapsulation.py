# OOP:- Object Oriented Programming in python is about
# modeling real-world concepts using objects and classes.

# Organizing code so its reusable, maintainable and scalable

# FOUR CORE PRINCIPLES OF OOP:-

# Encapsulation
    # Bundling Data and Methods together and 
    # controlling access to them.

    # Encapsulation protects an objects internal 
    # state from an unintended interface.

    # WHY ENCAPSULATION MATTERS:-
        # Prevents accidental modification of data
        # Makes code easier to debug and maintain
        # Clearly defines how an object should be used.

    # Encapsulation in python using naming conventions:-
        # Public --> var --> Accessible and accessible from everywhere.

        # Protected --> _var --> Internal use ()

        # Private --> __var --> name-mangled, harder to access.

class InstaAccount:
#   is_personal = True               # Class Variable
  def __init__(self, profile, post, story):
#         self.profile = profile       # public instance variable
#         self._post = post            # protected instance variable
#         self.__story = story         # private instance variable

#     def account_info(self):
#         return f"Account Type: {self.is_personal}\nAccount Profile: {self.profile}\nAccount Post: {self._post}\nAccount Story: {self.__story}"

#     def access_story(self):
        return f"Acount Story: {self.__story}"

# Farah_Insta_Account = InstaAccount('Angry-Farah', 'Iron-Man', 'Black Panther Reel')
# # print(Farah_Insta_Account.account_info())

# print(Farah_Insta_Account.profile)  # Public Instance Variable
# print(Farah_Insta_Account._post)
# # print(Farah_Insta_Account.__story)  #AttributeError

# # print(Farah_Insta_Account.access_story())

#print(Farah_Insta_Account._InstaAccount__story)

# -------------------------------------
# Write a class for Book-> Use all types of variables and 
# implement Encapsulation.
# class Book:
#     type= 'education'
#     def __init__(self,book_id,book_name,book_price):
#         self.book_id = book_id #prv
#         self._book_name=book_name #_
#         self.__book_price=book_price #pro
#     def newbook_info(self):
#         return f"bookid:{self.book_id}\nbookname:{self._book_name}\nbookprice:{self.__book_price}\nType of book: {self.type}"
    


# b1 = Book(1,'oloa', 340)
# print(b1.newbook_info())



# Abstraction

# Inheritance
# 
# Polymorphism
