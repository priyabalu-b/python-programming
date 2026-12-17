name1 = "classiccal"
print(type(name1))
print(name1)
#indexing#
print(name1[0])
print(name1[-2])
print(name1[4])

#string slicing
print(name1[0:2])
print(name1[::-2])
print(name1[2:1])

#string methods
print(name1.upper())
print(name1.lower())
print(name1.islower())
print(name1.isupper())
print(name1.split())
print(name1.find("classical"))
print(name1.title())

#sample program

name = "python programming"

print(name.upper())
print(name.capitalize())
print(name.replace("python", "Java"))
print(name.title())
print(name[0:6])
print("Length:", len(name))
#reverse string
name =  input("enter a word")
print("reverse:",name[::-1])
