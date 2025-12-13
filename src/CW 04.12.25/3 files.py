# file = open("example.txt", "a")
# file.write("Hello World\n")
# file.write("Test file")
# file.close()


# file = open("example.txt", "r")
# content = file.read()
# print(content)
# file.close


with open("example1.txt", "a") as file:
    file.write("Hello World\n")
    file.write("Test file")


with open("example.txt", "r") as file:
    content = file.read()
print(content)