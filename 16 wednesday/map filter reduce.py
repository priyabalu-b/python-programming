#used to process collections like lists and tuples.
#map()
#map(function, iterable)

numbers = [1, 2, 3, 4, 5]
def double(n):
    return n * 2
result = map(double, numbers)
print(list(result))


#lambda with map
numbers = [10, 20, 30]
result = map(lambda x: x + 5, numbers)
print(list(result))

#filter()
#filter(function, iterable)
numbers = [1, 2, 3, 4, 5, 6]
result = filter(lambda x: x % 2 == 0, numbers)
print(list(result))

#reduce()
#from functools import reduce reduce(function, iterable)
#example find sum
from functools import reduce
numbers = [10, 20, 30, 40]
result = reduce(lambda a, b: a + b, numbers)
print(result)


#example prog

from functools import reduce
marks = [35, 60, 45, 80, 90]
# Step 1: Add grace marks
updated_marks = list(map(lambda x: x + 5, marks))
# Step 2: Select passed students
passed = list(filter(lambda x: x >= 50, updated_marks))
# Step 3: Calculate total marks
total = reduce(lambda a, b: a + b, passed)
print("Original Marks:", marks)
print("Updated Marks:", updated_marks)
print("Passed Marks:", passed)
print("Total Passed Marks:", total)