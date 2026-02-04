# Classes:-

class Xyz:
    z = 'Zebra'

    def __init__(self, p:int, q:str, r:list):
        self.p = p    # public
        self._q = q   # protected
        self.__r = r  # private

    def m1(self):
        return "Hello from m1 method of class Xyz"
    
    @classmethod
    def m2(cls):
        return "Hello from m2 method of Xyz"
    
    @staticmethod
    def m3():
        return "Hello From m3 omethod of Xyz"
    
    @classmethod
    def m4(cls):
        return f"The value of z is {cls.z}"
    
    @staticmethod
    def m5(y:int):
        return f"The value you provided for y is {y}"
    
    def acessor(self):
        return f"p = {self.p}\nq = {self._q}\nr = {self.__r}"
    
    def p_modifier(self, new_p:int):
        if new_p:
            self.p = new_p
        return f"You have successfully modied the value of p: {self.p}"
    
    def q_modifier(self, new_q:str):
        if new_q:
            self._q = new_q
        return f"You have successfully modied the value of q: {self._q}"
    
    def r_modifier(self, new_r:list):
        if new_r:
            self.__r = new_r
        return f"You have successfully modied the value of r: {self.__r}"
   
    

inst1 = Xyz(5, "Alia", [1, 2, 3])


inst1.r_modifier(100)

print(inst1.acessor())


# class Aaa:
#     d='flase'
#     def __init__(self,bal,acc,persol):
#         self.bal=bal
#         self._acc=acc
#         self.__persol=persol
#     def 

#getters and setters
class Mno:
    def __init__(self,w:float):
        self._w=w
        

        @property       #accessor/getter
        def w(self):
            return self._w
        @w.setter
        def w(self,new_w:float):
            if not isinstance(new_w,float):
                raise TypeError
            self.w=new_w
            return f"Successfully you have modified the value of w:{ }"
        
obj2=Mno(5.5)
print(obj2.w)
obj2.w=8.9
print(obj2.w)