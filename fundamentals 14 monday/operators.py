#ARITHMETIUC OPERATOR

a = int(input("enter a:"))
b = int(input("enter b:"))

print("addition:",a+b)
print("subtraction:",a-b)
print("multiplication:",a*b)
print("division:",a/b)
print("floor division:",a//b)
print("modulus:",a%b)
print("power:",a**b)


#find last digit#

num = int(input("enter number:"))
last_digit = num%10
print("last didgit:",last_digit)

#quotient and remainder
a = 25
b = 5
print("quo:",a//b)
print("rem:",a%b)


#assignment operator

a = 10
a += 5
print(a)
a *= 2
print(a)
a -= 4
print(a)
a /= 5
a %= 5
a **= 4
a //=9
print(a)

#comparison operators

a = 20
b = 10

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

#logical operators#

age = int(input("Enter age: "))
citizen = True
if age >= 18 and citizen:
    print("Eligible to vote")
else:
    print("Not eligible")

    #bitwise operator
a = 5
b = 3
print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)

#membership operator
fruits = ["apple", "banana", "mango"]

print("apple" in fruits)
print("orange" not in fruits)
print("grapes" in fruits)

#identity operators

a = [10,20]
b = a
c = [10,20]
print(a == c)
print(a is b)
print(a is c)
print(a is not c)

q=40+5*2
print(q)

#even or odd
num = int(input("Enter a number:"))
if num % 2 ==0:
    print("even number")
else:
    print("odd number")

   