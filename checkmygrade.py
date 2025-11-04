# checkmygrade.py
import os
import time
from models import Student, Course, Professor, LoginUser

def clear_csv_files():
    """Delete old CSVs to start clean (useful for repeated runs)."""
    for file in ["students.csv", "courses.csv", "professors.csv", "login.csv"]:
        if os.path.exists(file):
            os.remove(file)
    print("🧹 Cleared old CSV files.\n")


def main():
    print("=== CheckMyGrade - Demo Application ===")

    # Reset for clean test run
    clear_csv_files()

    # ---------- COURSE TEST ----------
    print("\n📘 Testing Course add/update/delete:")
    Course.add("DATA200", "Data Science", "Intro to analytics", "3")
    Course.add("CS100", "Intro to Programming", "Python basics", "3")
    print("All courses:", Course.all())

    Course.update("DATA200", description="Updated Data Science course")
    print("After update:", Course.all())

    Course.delete("CS100")
    print("After delete:", Course.all())

    # ---------- PROFESSOR TEST ----------
    print("\n👨‍🏫 Testing Professor add/update/delete:")
    Professor.add("P001", "Dr. Smith", "smith@sjsu.edu", "Senior", "DATA200")
    Professor.add("P002", "Dr. Lee", "lee@sjsu.edu", "Assistant", "DATA200")
    print("All professors:", Professor.all())

    Professor.update("P002", rank="Associate")
    print("After update:", Professor.all())

    Professor.delete("P001")
    print("After delete:", Professor.all())

    # ---------- STUDENT TEST ----------
    print("\n🎓 Testing Student add/update/delete/search/sort:")
    Student.add("S001", "Sam", "Taylor", "sam@edu.com", "DATA200", "A", "94")
    Student.add("S002", "Mia", "Nguyen", "mia@edu.com", "DATA200", "B", "87")
    Student.add("S003", "Liam", "Rodriguez", "liam@edu.com", "DATA200", "A", "98")

    print("All students:")
    for s in Student.all():
        print(s)

    Student.update("S002", marks="90")
    print("\nAfter updating Mia's marks:")
    print(Student.all())

    print("\nSearching for sam@edu.com:")
    print(Student.search_by_email("sam@edu.com"))

    print("\nSorting students by marks (descending):")
    sorted_students = Student.sort_by("marks", reverse=True)
    for s in sorted_students:
        print(s)

    Student.delete("S001")
    print("\nAfter deleting Sam:")
    for s in Student.all():
        print(s)

    # ---------- LOGIN TEST ----------
    print("\n🔐 Testing Login add/authentication:")
    LoginUser.add("sam@edu.com", "Welcome12#", "student")
    LoginUser.add("admin@school.com", "AdminPass", "admin")

    print("All logins:", LoginUser.all())

    print("\nAuthenticating sam@edu.com with correct password:")
    print(LoginUser.authenticate("sam@edu.com", "Welcome12#"))

    print("Authenticating sam@edu.com with wrong password:")
    print(LoginUser.authenticate("sam@edu.com", "WrongPass"))

    # ---------- TIMING TESTS ----------
    print("\n⏱️ Timing 1000-student insert and sort test:")
    start = time.time()
    for i in range(1000):
        Student.add(f"stu{i}", f"First{i}", f"Last{i}", f"user{i}@edu.com", "DATA200", "B", str(70 + i % 30))
    mid = time.time()
    Student.sort_by("marks", reverse=True)
    end = time.time()

    print(f"Add 1000 students: {mid - start:.3f} seconds")
    print(f"Sort operation: {end - mid:.3f} seconds")

    print("\n✅ All operations completed successfully.")


if __name__ == "__main__":
    main()
