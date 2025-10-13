from lms import Course, Student, Teacher

def main():
# ======================
# Example usage
# ======================

# Create teacher and students
 t1 = Teacher("Dr. Smith", "smith@uni.edu", 101)
 t2 = Teacher("Dr. John", "john@uni.edu", 102) 
 s1 = Student("Alice", "alice@gmail.com", 1)
 s2 = Student("Bob", "bob@gmail.com", 2)
 s3 = Student("lisa", "lisa@gmail.com", 3)
 s4 = Student("John", "john@gmail.com", 4)
# Create a course
 c1 = Course("Python Programming", "CS101")
 c2 = Course("Data Structure Algorithm", "DS102")

# Assign teacher and enroll students
 t1.assign(c1)
 s1.enroll(c1)
 s2.enroll(c1)

 t2.assign(c2)
 s3.enroll(c2)
 s4.enroll(c2)

# Display information
 c1.course_info()
 t1.view_courses()
 s1.view_courses()
 s2.view_courses()

 c2.course_info()
 t2.view_courses()
 s3.view_courses()
 s4.view_courses()
 
if __name__ == "__main__":
    main()
