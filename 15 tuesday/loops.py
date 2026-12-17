#for loop
for number in range(1, 21):
    if number % 2 == 0:
        print(number)

        #example
        number = int(input("Enter a number: "))
for i in range(1, 11):
    print(number, "x", i, "=", number * i)

    #iteration through strings and loops
    name = "Python"
for letter in name:
    print(letter)

    fruits = ["Apple", "Mango", "Orange"]
for fruit in fruits:
    print(fruit)




    #while loop

    number = 1
while number <= 10:
    print(number)
    number = number + 1


    #imp reverse number

    number = int(input("Enter a number: "))
reverse = 0
while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number = number // 10
print("Reversed number:", reverse)

#nested loop  -patterns
#rectangle
for row in range(1, 5):
    for column in range(1, 6):
        print("*", end=" ")
    print()
    #right triangle
for row in range(1, 6):
    for column in range(row):
        print("*", end=" ")
    print()
#number 
for row in range(1, 6):
    for column in range(1, row + 1):
        print(column, end=" ")
    print()

    #prime no checking
number = int(input("Enter a number: "))
if number <= 1:
    print("Not a prime number")
else:
    is_prime = True
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break
    if is_prime:
        print("Prime number")
    else:
        print("Not a prime number")