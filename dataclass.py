from dataclasses import dataclass
@dataclass
class car:
    name:str
    colour: str
    logo:str="yes"
    
h=car("audi","red")
a=car("audi","red","yes")
h.name="bmw"
print(h)
print(a)
#############
@dataclass(frozen=True) #now it is immutable
class car:
    name:str
    colour: str
    logo:str="yes"
    
h=car("audi","red")
a=car("audi","red","yes")
h.name="bmw"
print(h)
print(a)
###############
@dataclass(order=True) #now it is arrange in order
class car:
    name:str
    colour: str
    logo:str="yes"
    
h=car("audi","red")
a=car("audi","red","yes")
h.name="bmw"
print(h)
print(a)