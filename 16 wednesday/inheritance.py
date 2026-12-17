class Father:

    def show_father(self):
        print("This is Father class")


class Son(Father):

    def show_son(self):
        print("This is Son class")


obj = Son()

obj.show_father()
obj.show_son()

#single inheritances

class Animal:
    def eat(self):
        print("Animal eats food")
class Dog(Animal):
    def bark(self):
        print("Dog barks")
dog = Dog()
dog.eat()
dog.bark()
