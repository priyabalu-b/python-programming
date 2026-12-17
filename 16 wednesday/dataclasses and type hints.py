# Type Hints – Specify what type of data a variable or function is expected to use.
# Dataclasses – Create classes mainly used to store data with less code.


#without type hints
name = "Priya"
age = 20
mark = 90.5

#with type hints
name: str = "Priya"
age: int = 20
mark: float = 90.5

# type hints in func
name: str = "Priya"
age: int = 20
mark: float = 90.5

#type hint with different dt
def student_details(name: str, age: int, passed: bool) -> str:
    return f"{name}, {age}, Passed: {passed}"
print(student_details("Priya", 20, True))

#typehints with lists
marks: list[int] = [80, 90, 75]
def calculate_total(values: list[int]) -> int:
    return sum(values)
print(calculate_total(marks))

#typehints with optional values

def display_name(name: str | None) -> None:
    if name is None:
        print("Name not provided")
    else:
        print(name)
display_name("Priya")
display_name(None)

#dataclass
#Python provides the dataclasses module to create dataclasses.


from dataclasses import dataclass
@dataclass
class Student:
    name: str
    age: int
s1 = Student("Priya", 20)
print(s1)

#dataclass with default values

from dataclasses import dataclass
@dataclass
class Employee:
    name: str
    salary: int = 20000
e1 = Employee("Priya")
e2 = Employee("Ramya", 30000)
print(e1)
print(e2)

#dataclass with methods

from dataclasses import dataclass
@dataclass
class Student:
    name: str
    mark: int
    def result(self) -> str:
        if self.mark >= 50:
            return "Pass"
        return "Fail"
s1 = Student("Priya", 85)
print(s1.name)
print(s1.result())

#comparing two dataclass objects

from dataclasses import dataclass
@dataclass
class Product:
    name: str
    price: int
p1 = Product("Laptop", 50000)
p2 = Product("Laptop", 50000)
print(p1 == p2)

#example program
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    roll_no: int
    marks: list[int]

    def total(self) -> int:
        return sum(self.marks)

    def average(self) -> float:
        return self.total() / len(self.marks)

    def result(self) -> str:
        if self.average() >= 50:
            return "Pass"
        return "Fail"


students: list[Student] = [
    Student("Priya", 101, [80, 90, 85]),
    Student("Ramya", 102, [40, 45, 50]),
    Student("Divya", 103, [75, 80, 90])
]

for student in students:
    print("\nStudent:", student.name)
    print("Roll No:", student.roll_no)
    print("Total:", student.total())
    print("Average:", student.average())
    print("Result:", student.result())