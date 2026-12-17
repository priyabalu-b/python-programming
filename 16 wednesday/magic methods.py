print(10 + 20)
print(len("Python"))

#__init__()
class Student:
    def __init__(self, name):
        self.name = name
student = Student("Priya")
print(student.name)

#__str__()

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"{self.name}, {self.age}"
student = Student("Priya", 20)
print(student)

#__len__()

class ShoppingCart:
    def __init__(self, items):
        self.items = items
    def __len__(self):
        return len(self.items)
cart = ShoppingCart(["Pen", "Book", "Pencil"])
print(len(cart))

#__add__()

class Number:
    def __init__(self, value):
        self.value = value
    def __add__(self, other):
        return self.value + other.value
num1 = Number(10)
num2 = Number(20)
print(num1 + num2)

#__eq__()

class Student:
    def __init__(self, mark):
        self.mark = mark
    def __eq__(self, other):
        return self.mark == other.mark
student1 = Student(85)
student2 = Student(85)
print(student1 == student2)

#__repr__()
class Student:
    def __init__(self, name):
        self.name = name
    def __repr__(self):
        return f"Student('{self.name}')"
student = Student("Priya")
print(repr(student))



#example program


class ShoppingCart:

    def __init__(self, items):
        self.items = items

    # Display cart details
    def __str__(self):
        return "Shopping Cart: " + ", ".join(self.items)

    # Count items
    def __len__(self):
        return len(self.items)

    # Combine two carts
    def __add__(self, other):
        return ShoppingCart(self.items + other.items)
    # Compare two carts
    def __eq__(self, other):
        return self.items == other.items
cart1 = ShoppingCart(["Pen", "Book"])
cart2 = ShoppingCart(["Pencil", "Bag"])
print(cart1)
print(cart2)
print("\nItems in Cart 1:", len(cart1))
cart3 = cart1 + cart2
print("\nCombined Cart:")
print(cart3)
print("Total Items:", len(cart3))
cart4 = ShoppingCart(["Pen", "Book"])
print("\nCart 1 and Cart 4 are equal:", cart1 == cart4)
