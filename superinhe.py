# super() in inheritance.

class Parent:
    def show(self):
        print("This is Parent")

class Child(Parent):
    def show(self):
        super().show()   # call Parent function
        print("This is Child")

obj = Child()
obj.show()