# Python program to check the current position of the file cursor using tell().

with open("textfile.text","r") as file:
    print("Intial cursor position:",file.tell())

    #read characters

    data = file.read(2)
    print("after reading 2 characters,cursor position:",file.tell())

    #read more characters
    data = file.read(8)
    print("After reading 8 more characters,cursor position:",file.tell())