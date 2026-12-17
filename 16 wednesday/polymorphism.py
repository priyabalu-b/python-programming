#method overloading
class Calculator:
    def add(self, a, b, c=0):
        return a + b + c
obj = Calculator()
print(obj.add(10, 20))
print(obj.add(10, 20, 30))

#operator overloading
print(10 + 20)
print("Hello " + "Python")