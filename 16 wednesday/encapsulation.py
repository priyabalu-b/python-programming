#public variable 
class Student:
    def __init__(self):
        self.name = "Priya"
student = Student()
print(student.name)


#protected variable
class Student:
    def __init__(self):
        self._mark = 85
student = Student()
print(student._mark)

#private variable
class Student:
    def __init__(self):
        self.__mark = 85
    def display(self):
        print("Mark:", self.__mark)
student = Student()
student.display()


#getter
def get_balance(self):
    return self.__balance
