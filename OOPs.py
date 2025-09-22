class car :
    #variables/attributes
    total_cars = 0  # class variable

    #constructor
    def __init__(self,usrbrand, usrmodel): # self is like this in other languages this refers to the current object
     
        self.__brand = usrbrand # private attribute
        self.model = usrmodel
        car.total_cars += 1  # increment class variable

    def get_brand(self): # instance method
        return self.__brand
    
    # method
    def honk(self):
        return f"{self.__brand} is honking: {self.model}!"
    
    def fuel_type(self, fuel): #polymorphism
        return "Petrol/Diesel"

    @staticmethod  # static method
    def general_desc(self):
        return "This is a car class"
    
    @staticmethod  # static method
    def general_withoutSelf():
        return "This is a car class without self keyword"
    @property  # getter method for private attribute
    def modelval(self):
        return self.__brand
       
    
car1 = car("Toyota", "Corolla") # Create an object of car class
#print(car1.__brand) # private attribute not accessible outside class
print(car1.model)  # public attribute accessible outside class
print(car1.honk())
print(car1.get_brand())  # accessing private attribute via public method
print(car1.fuel_type("Petrol"))
print(car.total_cars)  # accessing class variable
print(car.general_desc(car1))  # calling static method
print(car.general_withoutSelf())  # calling static method
print(car1.modelval)  # accessing private attribute via getter method

# Inheritance
class ElectricCar(car):  # car is base class
    #constructor
    def __init__(self, usrbrand, usrmodel, usrbattry):
        self.battry = usrbattry
        super().__init__(usrbrand, usrmodel) # super is used to call method of parent class 

    def fuel_type(self, fuel): # polymorphism
        return "Petrol/Diesel not used in Electric car"
    
my_tesla = ElectricCar("Tesla", "Model S", 100)
##print(my_tesla.__brand)  # Inherited attribute but private  not accessible outside class
print(my_tesla.battry)  # ElectricCar attribute
print(my_tesla.honk())  # Inherited method
print(my_tesla.get_brand())  # Inherited method
print(my_tesla.fuel_type("Electric"))  # Overridden method
print(ElectricCar.total_cars)  # Inherited class variable
print(ElectricCar.general_desc(my_tesla))  # Inherited static method
print(ElectricCar.general_withoutSelf())  # Inherited static method
#-- Encapsulation in Python --

#--polymorphism in Python --

# multiple inheritance
class HybridCar(car, ElectricCar):  # car and ElectricCar are base classes
    def fuel_type(self, fuel): # polymorphism
        return "Petrol/Diesel and Electric both used in Hybrid car"
my_honda = HybridCar("Honda", "Accord", 50)
print(my_honda.fuel_type("Hybrid"))  # Overridden method
print(HybridCar.total_cars)  # Inherited class variable
print(HybridCar.general_desc(my_honda))  # Inherited static method
print(HybridCar.general_withoutSelf())  # Inherited static method
