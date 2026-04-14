#  Write a Python program to demonstrate the use of local and global variables in a class.

x = 10 #global variable

class var:
    def show(self):
        x = 5   # Local variable
        print("Local x:", x)

    def display(self):
        print("Global x:", x)

obj = var()

obj.show()
obj.display()
