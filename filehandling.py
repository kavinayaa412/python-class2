file = open("filehandling.txt", "r")
data = file.read()
print(data)

file = open("filehandling.txt", "r")
data1 = file.readline()
print(data1)


file = open("filehandling.txt", "r")
data2 = file.readlines()
print(data2)

# file = open("demo.txt", "w")
# content = "file handling"
# file.write(content)
# print("successful")


# file = open("newfile.txt", "w")
# content = "Hello world"
# file.write(content)

# file = open("demo.txt", "a")
# content = "file handling is easy"
# file.write(content)

# file = open("demo.txt", "a")
# content = "file handling is not easy"
# file.write(content)

# import os
# os.rename("demo.txt", "test.txt")
# os.mkdir("filehandling")
# os.remove("newfile.txt")