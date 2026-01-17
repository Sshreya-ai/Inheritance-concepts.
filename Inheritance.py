#Create a parent class Person with method show() that prints "Person details".
#Create a child class Student. Create an object and call the method.
class Person:
    def show(self):
        print("Person details")

class Student(Person):
    pass

s = Student()
s.show()
#Create a class Vehicle with method move().
#Create a class Car that inherits Vehicle and call the inherited method.
class Vehicle:
    def move(self):
        print("Vehicle is moving")

class Car(Vehicle):
    pass

c = Car()
c.move()
#Create parent class Animal with method eat().
#Create child class Dog with its own method bark().
#Call both methods using a Dog object.
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

d = Dog()
d.eat()
d.bark()
#Create class Employee with method work().
#Create class Manager that inherits Employee.
#Create object and call work().
class Employee:
    def work(self):
        print("Employee is working")

class Manager(Employee):
    pass

m = Manager()
m.work()
#Create class Shape with method draw().
#Create child class Circle that inherits Shape and call draw().
class Shape:
    def draw(self):
        print("Drawing shape")
class Circle(Shape):
    pass


c = Circle()
c.draw()
#Create class Teacher with method teach().
#Create class MathTeacher that inherits Teacher.
#Call the inherited method.
class Teacher:
    def teach(self):
        print("Teacher is teaching")


class MathTeacher(Teacher):
    pass


mt = MathTeacher()
mt.teach()
#Create class Bank with method details().
#Create child class Account and call parent method using Account object.
class Bank:
    def details(self):
        print("Bank details")


class Account(Bank):
    pass


a = Account()
a.details()
#Create parent class Computer with method power_on().
#Create child class Laptop and call inherited method.
class Computer:
    def power_on(self):
        print("Computer is powered on")


class Laptop(Computer):
    pass


l = Laptop()
l.power_on()
#Create class Mobile with method call().
#Create class Smartphone that inherits Mobile.
#Create object and call the method.
class Mobile:
    def call(self):
        print("Calling from mobile")


class Smartphone(Mobile):
    pass


s = Smartphone()
s.call()
