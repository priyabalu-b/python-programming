a = [30,50,60,70]
b = ["orange","banana","grapes","almond"]
c = [10,"kotlin",4.0,True]
b.append("amla")
a.extend(c)
print(a,b,c)
print(a)
print(b)
print(c)
#index slicing
numbers = [10, 20, 30, 40, 50]
print(numbers[0])
print(numbers[-1])
print(numbers[1:4])
print(numbers[::-1])

#duplicate removal
numbers = [10,40,30,10,30,45,50]
unique = list(set(numbers))
print(unique)
# large number
numbers = [10,25,50,5,3]
print("largest:",max(numbers))
x =  numbers.pop()
numbers.sort()
print(x)
print(numbers)

# nested list
students = [
    ["Priya", 90],
    ["Ramya", 85],
    ["Nithya", 95]
]
print(students[0])
print(students[0][0])
print(students[1][1])

#list comprehension
numbers = [1, 2, 3, 4, 5, 6]
even = [n for n in numbers if n % 2 == 0]
print(even)

#sample
marks = [85, 90, 75, 80, 95]
marks.append(88)
marks.remove(75)
marks.insert(0,56)
print("Marks:", marks)
print("Highest:", max(marks))
print("Lowest:", min(marks))
print("Total:", sum(marks))
print("Average:", sum(marks) / len(marks))
