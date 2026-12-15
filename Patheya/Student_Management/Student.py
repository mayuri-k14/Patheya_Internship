class Student:
    def __init__(self, roll_no:int,name:str,age:int,course:str)->None:
        self.roll_no =roll_no
        self.name =name
        self.age =age
        self.course =course

    def display(self)->None:
        print("Roll Number:",self.roll_no)
        print("Name:",self.name)
        print("Age:",self.age)
        print("Course:",self.course)
