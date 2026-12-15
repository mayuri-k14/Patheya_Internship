from Student import Student


class StudentManagement:

    def __init__(self):
        self.students=[]

    # Add Student
    def add_student(self)->None:
        try:
            roll_no = int(input("Enter Roll Number: "))

            for student in self.students:
                if student.roll_no == roll_no:
                    print("Roll Number already exists!")
                    return

            name=input("Enter Student Name: ")
            age=int(input("Enter Age: "))
            course=input("Enter Course: ")

            s = Student(roll_no, name, age, course)
            self.students.append(s)

            print("Student added successfully!")

        except ValueError:
            print("Please enter valid numbers.")

    # Display Students
    def display_students(self)->None:
        if len(self.students) == 0:
            print("No student records found.")
        else:
            for student in self.students:
                student.display()

    # Update Student
    def update_student(self)->None:
        try:
            roll_no=int(input("Enter Roll Number to update: "))

            for student in self.students:
                if student.roll_no == roll_no:

                    student.name = input("Enter New Name: ")
                    student.age = int(input("Enter New Age: "))
                    student.course = input("Enter New Course: ")

                    print("Student updated successfully!")
                    return

            print("Student not found.")

        except ValueError:
            print("Please enter valid numbers.")

    # Delete Student
    def delete_student(self)->None:
        try:
            roll_no=int(input("Enter Roll Number to delete: "))

            for student in self.students:
                if student.roll_no == roll_no:
                    self.students.remove(student)
                    print("Student deleted successfully!")
                    return

            print("Student not found.")

        except ValueError:
            print("Please enter a valid Roll Number.")
