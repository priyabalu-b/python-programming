#zero division error 
a = 29
b = 0
print(a / b)

#syntax error
if 10 > 5:
    print("Yes")

#runtime error
print(10/0)

#logical error
length = 10
breadth = 5
area = length + breadth

#try and except
try:
    number = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")

#multiple except 
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(result)
except ValueError:
    print("Enter numbers only")
except ZeroDivisionError:
    print("Cannot divide by zero")

    #else 
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Invalid input")
else:
    print("Your number is:", number)

    #finally block
try:
    print("Program started")

except:
    print("Error occurred")

finally:
    print("Program completed")

#raise key
age = 15
if age < 18:
    raise ValueError("Not eligible")
print("Eligible")

#simple example program
def calculate_marks():
    try:
        name = input("Enter student name: ")
        marks = []
        for i in range(3):
            mark = int(input("Enter mark: "))
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")
            marks.append(mark)
        total = sum(marks)
        average = total / 3
    except ValueError as error:
        print("Error:", error)
    else:
        print("\nStudent Name:", name)
        print("Total:", total)
        print("Average:", average)
        if average >= 50:
            print("Result: Pass")
        else:
            print("Result: Fail")
    finally:
        print("Calculation completed")
calculate_marks()