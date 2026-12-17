#Generators, return, yield keyword

#return
#Returns a value and ends the function
def numbers():
    return 10
    return 20
    return 30
print(numbers())


#yield
#Produces a value and pauses the function
def numbers():
    yield 10
    yield 20
    yield 30

for number in numbers():
    print(number)

    #generator function must contain yield



#g with loop
def fruits():
    yield "Apple"
    yield "Mango"
    yield "Orange"
for fruit in fruits():
    print(fruit)

#g with params
def multiplication_table(number):
    for i in range(1, 6):
        yield number * i
for value in multiplication_table(5):
    print(value)

#generator expressions it was works like a comprehensions.
numbers = [x * x for x in range(1, 6)]
print(numbers)