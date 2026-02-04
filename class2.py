#creat bank_accoun class
#variable typlebank s
#1)class variables
# 2) instance variable
# 3)static variable
#methods types
#1)class method
# 2)insance method
# 3)static method
class  Bank_account:#class header
    name="hdfc"#class variable
    def __init__(self,ac_holder:str,balance:float,branch:str,ac_type:str):
        #intializer/consctor
        self.ac_holder=ac_holder #instance variable
        self.balance=balance         #instance variable
        self.branch=branch         #instance variable
        self.ac_type=ac_type          #instance variable
  #  methods
    def ac_details(self):
        return f"account owner: {self.ac_holder}\naccount type: {self.ac_type}\nbank name: {self.name}\nbranch name: {self.branch}"
    
    #a instance variable can be accessed by instance method
    def balance_inquiry(self):
        return f"account balance:{self.balance}"
#a class variable can be accessed by instance method
b1=Bank_account("navyasri",10000,"hyderabad","saving")
print(b1.ac_details())
print(b1.balance_inquiry())