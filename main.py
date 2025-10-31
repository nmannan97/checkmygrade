from student import Student
from professor import Professor
from course import Course
from grade import Grade
from login import LoginUser

if __name__ == '__main__':
    # Example usage
    LoginUser.register("admin", "password123")
    print("Login valid?", LoginUser.authenticate("admin", "password123"))

    Student.add("1", "Alice", "alice@example.com")
    Professor.add("p1", "Dr. Smith", "Math")
    Course.add("c1", "Calculus", "p1")
    Grade.add("1", "c1", "85")
    Grade.add("1", "c1", "90")

    print("Students:", Student.list())
    print("Professors:", Professor.list())
    print("Courses:", Course.list())
    print("Grades:", Grade.list())
    print("Alice avg:", Grade.average("1"))
    print("Alice median:", Grade.median("1"))