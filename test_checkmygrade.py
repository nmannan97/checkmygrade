# test_checkmygrade.py
import unittest
import time
from models import Student, Course, Professor, LoginUser
from utils import write_csv

class TestCheckMyGrade(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # reset files to empty
        write_csv(Student.FILE, Student.FIELDS, [])
        write_csv(Course.FILE, Course.FIELDS, [])
        write_csv(Professor.FILE, Professor.FIELDS, [])
        write_csv(LoginUser.FILE, LoginUser.FIELDS, [])

    def test_01_add_1000_students(self):
        # add a course first
        Course.add("DATA200", "Data Science")

        start = time.time()
        for i in range(1000):
            sid = f"stu{i}"
            Student.add(sid, f"F{i}", f"L{i}", f"user{i}@mail.com", "DATA200", "A", str(90 + (i % 10)))
        end = time.time()
        print(f"\nAdded 1000 students in {(end - start):.4f} seconds")

        self.assertEqual(len(Student.all()), 1000)

    def test_02_search_timing(self):
        start = time.time()
        hits = Student.search_by_email("user500@mail.com")
        end = time.time()
        print(f"Search time: {(end - start)*1000:.3f} ms")
        self.assertEqual(len(hits), 1)

    def test_03_sort_timing(self):
        start = time.time()
        sorted_marks = Student.sort_by("marks", reverse=True)
        end = time.time()
        print(f"Sort time: {(end - start)*1000:.3f} ms")
        self.assertTrue(len(sorted_marks) >= 1000)

    def test_04_course_crud(self):
        Course.add("CS101", "Intro to CS")
        self.assertTrue(any(c["course_id"] == "CS101" for c in Course.all()))
        Course.update("CS101", course_name="Intro to CS - updated")
        updated = [c for c in Course.all() if c["course_id"] == "CS101"][0]
        self.assertEqual(updated["course_name"], "Intro to CS - updated")
        Course.delete("CS101")
        self.assertFalse(any(c["course_id"] == "CS101" for c in Course.all()))

    def test_05_prof_crud(self):
        Professor.add("p1", "Dr A", "a@mail.com", "Senior", "DATA200")
        self.assertTrue(any(p["professor_id"] == "p1" for p in Professor.all()))
        Professor.update("p1", name="Dr A Updated")
        updated = [p for p in Professor.all() if p["professor_id"] == "p1"][0]
        self.assertEqual(updated["name"], "Dr A Updated")
        Professor.delete("p1")
        self.assertFalse(any(p["professor_id"] == "p1" for p in Professor.all()))

if __name__ == "__main__":
    unittest.main()
