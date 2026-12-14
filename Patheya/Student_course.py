class course:
    def __init__(self,course_name,duration):
        self.course_name=course_name
        self.duration=duration
    def display_course(self):
        print("Course Name: ",self.course_name)
        print("Course Duration: ",self.duration)

class student(course):
    def __init__(self,name,age,course_name,duration):
        super().__init__(course_name, duration)
        self.name=name
        self.age=age

    def display_student(self):
            print("Student Name: ",self.name)
            print("Student's Age: ",self.age)

s1=student("Rahul",21,"BCA","3 Years")
print("Student Details")
s1.display_student()
print("Course Details")
s1.display_course()
