    #file handling 

file = open("student.txt", "w")
file.write("Name: Priya\n")
file.write("Department: CSE IoT\n")
file.write("Mark: 90\n")
file.close()
print("File created successfully")

#read 
file = open("student.txt", "r")
content = file.read()
print(content)
file.close()

#readline &readlines
file = open("student.txt", "r")
content = file.readline()
content = file.readlines()
print(content)
file.close()

#write  using with
with open("message.txt", "w") as file:
    file.write("Hello Python")
    file.write("\nLearning File Handling")
print("File saved successfully")

