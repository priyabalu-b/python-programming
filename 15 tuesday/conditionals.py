#if statement
age = 20
if age >= 18:
    print("You are eligible to vote")

    #if else statement
number = int(input("Enter a number: "))
if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

    #positive negative or zero 

    number = int(input("Enter a number: "))
if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("The number is zero")
#login validation
    username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin" and password == "1234":
    print("Login successful")
else:
    print("Invalid username or password")


    #nested if
    age = int(input("Enter your age: "))
if age >= 18:
    print("Age requirement satisfied")
    if age >= 21:
        print("You are 21 or older")
    else:
        print("You are between 18 and 20")
else:
    print("You are under 18")

    #if,if-else,elif
first = float(input("Enter first number: "))
second = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")
if operator == "+":
    print("Result:", first + second)
elif operator == "-":
    print("Result:", first - second)
elif operator == "*":
    print("Result:", first * second)
elif operator == "/":
    if second != 0:
        print("Result:", first / second)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")