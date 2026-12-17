from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self, name):
        self.name = name
    @abstractmethod
    def calculate_salary(self):
        pass
    def display_name(self):
        print("Employee:", self.name)
class Developer(Employee):
    def calculate_salary(self):
        print("Salary: Rs. 40000")
developer = Developer("Priya")
developer.display_name()
developer.calculate_salary()