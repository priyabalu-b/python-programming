#A function remembers the data of another function even after that function has completed
#closure
def outer():
    message = "Hello Python"

    def inner():
        print(message)

    return inner


result = outer()
result()

#closure with args

def multiplier(factor):
    def calculate(number):
        return number * factor
    return calculate
double = multiplier(2)
triple = multiplier(3)
print(double(5))
print(triple(5))

#closure with nonlocal (nonlocal-keyword)

def counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment
result = counter()
print(result())
print(result())
print(result())

#example prog

def discount_calculator(discount):
    def calculate(price):
        discount_amount = price * discount / 100
        final_price = price - discount_amount
        return final_price
    return calculate
student_discount = discount_calculator(10)
festival_discount = discount_calculator(20)
print(student_discount(1000))
print(festival_discount(1000))
