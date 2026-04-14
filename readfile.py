# Write a Python program to read the contents of a file and print them on the console.


with open("textfile.txt","r") as file:
    content = file.read()

print(content)