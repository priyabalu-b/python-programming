#List Comprehension, Dictionary Comprehension, Set Comprehension
#squares
squares = [i * i for i in range(1, 11)]
print(squares)

#cubes
cubes = [i ** 3 for i in range(1, 6)]
print(cubes)

#even 
numbers = [i for i in range(1, 21) if i % 2 == 0 ]
print(numbers)

#odd
numbers = [i for i in range(1, 21) if i % 2 != 0 ]
print(numbers)

