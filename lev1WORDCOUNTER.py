filename = input("Enter file name: ")

file = open(filename, "r")
content = file.read()

words = content.split()
print("Total words:", len(words))

file.close()
