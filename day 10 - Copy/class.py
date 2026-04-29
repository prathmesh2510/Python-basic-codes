# class Dog:       #class creation
#     species="Canine"     #class attribute
    
#     def __init__(self,name,age):
#         self.name=name        #instance attribute
#         self.age=age          #instance attribute

#     def display_info(self):   #method
#         return f"The name of dog is {self.name} and age is {self.age}"

# dog1=Dog("Buddy",3)          #object creation
# print(dog1.name)             #asscesing method
# print(dog1.age)
# print(dog1.display_info())
# print(dog1.species)


# dog2=Dog("tom",13)
# print(dog2.name)
# print(dog2.age)
# print(dog2.display_info())
# print(dog2.species)

#Q1
class Person:
    def __init__(self,name,age ):
        self.name=name
        self.age=age
per1=Person("Dhruv",23)
print(per1.name)
print(per1.age)

#Q2
class Car:
    def __init__(self,make,model):
        self.make=make
        self.model=model
    def display_info(self):
        return f"The car make in {self.make} and model is {self.model}"
car1=Car("India","SUV")
print(car1.display_info())

#Q3
class Person:
    def __init__(self,role,salary):
        self.role=role
        self.salary=salary
per2=Person("Engineer",500000)
print(per2.role)
print(per2.salary)

#Q4
class Book:
    def __init__(self,title="Unknown",author="Unknown"):
        self.title=title
        self.author=author

book1=Book()
print(book1.title)
print(book1.author)


#Q5
class Rectangle:
    def __init__(self,width,height):
        self.width=width
        self.height=height
    def calculate_area(self):
        return f"The Area of rectangle is {self.width*self.height}"

rec1=Rectangle(4,5)
print(rec1.calculate_area())


#Q6
class Person:
    def __init__(self,name):
        self.name=name
        print(f"{self.name} is created")
    
    def __del__(self):
        print(f"{self.name} is deleted ")
    
per1=Person("parvin")
print(per1.name)


del per1

#Q7
class Car:
    def __init__(self,make,model,year=None):
        self.make=make
        self.model=model
        self.year=year

    def display_info(self):
        if self.year:
            return f"the make is {self.make} model is {self.model} and year is {self.year}"
        else:
             return f"the make is {self.make} model is {self.model}"


car1=Car("India","SUV",2026)
print(car1.display_info())

car2=Car("TATA","compact suv")
print(car2.display_info())

#Q8
class Person:
    def __init__(self,age):
        self.age=age
    
    def display_info(self):
        if self.age<18:
            return ("person is minor")
        else:
            return ("person is adult")
per1=Person(12)
print(per1.display_info())