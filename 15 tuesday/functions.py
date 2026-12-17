def greet():
    print("Hi,how was ur day")
greet()

#func and args
def greet(name):
    print("Hello", name)
greet("adhvik")
greet("arav")


def add(a, b):
    print("Addition:", a + b)
add(10, 20)

def multiply(a,b):
    result = a*b
    return result
value = multiply(6,8)
print("value:",value)


# various types of args
#positional args
def student(name, age):
    print("Name:", name)
    print("Age:", age)
student("Priya", 20)


#keyword ags
def student(name, age):
    print("Name:", name)
    print("Age:", age)
student(age=20, name="Priya")

#default args

def greet(name="Student"):
    print("Hello", name)
greet()
greet("Priya")

#sample
# PYTHON FUNCTIONS 

# Basic Function
def welcome():
    print("\nWelcome to Student Management System")


#Function with Arguments
def student_details(name, age):
    print("Student Name:", name)
    print("Student Age:", age)


#Function with Return Value
def calculate_total(marks):
    return sum(marks)


#Function with Default Arguments
def department(name="CSE"):
    print("Department:", name)


#Function with Keyword Arguments
def display_student(name, age):
    print("Name:", name)
    print("Age:", age)


#Function with *args
def calculate_marks(*marks):
    print("All Marks:", marks)
    print("Total Marks:", sum(marks))


#Function with **kwargs
def student_info(**details):
    for key, value in details.items():
        print(key, ":", value)


#Lambda Function
square = lambda number: number * number


#Recursive Function
def factorial(number):
    if number == 0 or number == 1:
        return 1
    return number * factorial(number - 1)


#Global and Local Variables
college = "ABC College"
def show_college():
    name = "Python Student"
    print("College:", college)
    print("Student:", name)
welcome()
name = input("Enter student name: ")
age = int(input("Enter student age: "))
student_details(name, age)
department()
display_student(age=age, name=name)
marks = [85, 90, 95]
total = calculate_total(marks)
print("Total Marks:", total)
calculate_marks(85, 90, 95)
student_info(name=name, age=age, course="Python")
number = int(input("Enter number for square: "))
print("Square:", square(number))
number = int(input("Enter number for factorial: "))
print("Factorial:", factorial(number))
show_college()
