# ======================
# Mini LMS in Python OOP
# ======================

# Base class
class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def get_info(self):
        return f"Name: {self.name}, Email: {self.email}"


# Derived class - Student
class Student(Person):
    def __init__(self, name, email, student_id):
        super().__init__(name, email)
        self.student_id = student_id
        self.courses = []

    def enroll(self, course):
        self.courses.append(course)
        course.add_student(self)

    def view_courses(self):
        if not self.courses:
            print(f"{self.name} is not enrolled in any courses yet.")
        else:
            print(f"Courses for {self.name}:")
            for course in self.courses:
                print(f"- {course.course_name}")


# Derived class - Teacher
class Teacher(Person):
    def __init__(self, name, email, teacher_id):
        super().__init__(name, email)
        self.teacher_id = teacher_id
        self.courses = []

    def assign(self, course):
        self.courses.append(course)
        course.assign_teacher(self)

    def view_courses(self):
        if not self.courses:
            print(f"{self.name} is not assigned to any courses yet.")
        else:
            print(f"Courses taught by {self.name}:")
            for course in self.courses:
                print(f"- {course.course_name}")


# Course class
class Course:
    def __init__(self, course_name, course_code):
        self.course_name = course_name
        self.course_code = course_code
        self.teacher = None
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def assign_teacher(self, teacher):
        self.teacher = teacher

    def course_info(self):
        print(f"\nCourse: {self.course_name} ({self.course_code})")
        print(f"Teacher: {self.teacher.name if self.teacher else 'Not assigned'}")
        print("Students:")
        if self.students:
            for s in self.students:
                print(f"- {s.name}")
        else:
            print("No students enrolled yet.")


