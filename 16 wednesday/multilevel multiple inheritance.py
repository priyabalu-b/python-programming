#multilevel inheritance
class Grandfather:
    def house(self):
        print("Grandfather has a house")
class Father(Grandfather):
    def car(self):
        print("Father has a car")
class Son(Father):
    def bike(self):
        print("Son has a bike")
obj = Son()
obj.house()
obj.car()
obj.bike()



#multiple inheritance
class Father:
    def skill1(self):
        print("Father: Driving")
class Mother:
    def skill2(self):
        print("Mother: Cooking")
class Child(Father, Mother):
    def skill3(self):
        print("Child: Programming")
obj = Child()
obj.skill1()
obj.skill2()
obj.skill3()


#hierachical inheritance
class Animal:
    def eat(self):
        print("Animal eats")
class Dog(Animal):
    def bark(self):
        print("Dog barks")
class Cat(Animal):
    def meow(self):
        print("Cat meows")
dog = Dog()
cat = Cat()
dog.eat()
dog.bark()
cat.eat()
cat.meow()


#hybrid 
class Person:

    def display_person(self):
        print("Person details")


class Student(Person):

    def study(self):
        print("Student studies")


class Employee(Person):

    def work(self):
        print("Employee works")


class Intern(Student, Employee):

    def training(self):
        print("Intern attends training")


obj = Intern()

obj.display_person()
obj.study()
obj.work()
obj.training()

#method overriding
class Animal:
    def sound(self):
        print("Animal makes a sound")
class Dog(Animal):
    def sound(self):
        print("Dog barks")
obj = Dog()
obj.sound()