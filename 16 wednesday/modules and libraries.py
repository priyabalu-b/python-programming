import math
import statistics
import random

name = input("Enter student name: ")
marks = []
for i in range(3):
    mark = int(input("Enter mark: "))
    marks.append(mark)
total = sum(marks)
average = statistics.mean(marks)
print("\n--- Student Result ---")
print("Name:", name)
print("Total:", total)
print("Average:", average)
print("Rounded Average:", math.ceil(average))
if average >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")
print("Random Verification Number:", random.randint(1000, 9999))