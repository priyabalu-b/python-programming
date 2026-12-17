numbers = (10, 20, 30, 40)
print(numbers)
print(numbers[0])
print(numbers[-1])
print(numbers[1:3])
print(numbers.count(10))
print(numbers.index(20))

#sample
student = ("Priya", 20, "CSE")
name, age, department = student
print(name)
print(age)
print(department)

#sets

num = {10, 20, 30, 40}
r = set(num)
print(r)
print(num)


fruits = {"Apple", "Mango","pineapple"}
fruits.add("Orange")
fruits.update(["Grapes", "Banana"])
fruits.remove("pineapple")
fruits.discard("30")
print(fruits)

a = {10, 20}
b = {10, 20, 30, 40}

print(a.issubset(b))
print(b.issuperset(a))