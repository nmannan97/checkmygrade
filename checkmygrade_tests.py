import unittest
import csv
import os
import time
from student import StudentManager
from course import CourseManager
from professor import ProfessorManager

class TestCheckMyGrade(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.student_mgr = StudentManager()
        cls.course_mgr = CourseManager()
        cls.prof_mgr = ProfessorManager()

        # Pre-load 1000 student records
        for i in range(1000):
            cls.student_mgr.add_student(f"Student{i}", f"student{i}@email.com", i % 4 + 1)

        # Save to CSV to simulate a run
        cls.student_mgr.save_students()

    def test_add_modify_delete_student(self):
        sm = self.student_mgr
        sid = sm.add_student("Test Student", "test@student.com", 2)
        self.assertIn(sid, sm.students)

        sm.modify_student(sid, name="Modified Student", email="mod@student.com")
        self.assertEqual(sm.students[sid].name, "Modified Student")

        sm.delete_student(sid)
        self.assertNotIn(sid, sm.students)

    def test_load_and_search_students(self):
        sm = StudentManager()
        sm.load_students()

        start = time.time()
        results = sm.search_students("student500")
        duration = time.time() - start

        self.assertGreater(len(results), 0)
        print(f"\nSearch completed in {duration:.6f} seconds")

    def test_sort_students_by_email(self):
        sm = self.student_mgr

        start = time.time()
        sorted_students = sm.sort_students(key="email", reverse=False)
        duration = time.time() - start

        self.assertEqual(sorted_students[0].email, min([s.email for s in sm.students.values()]))
        print(f"\nSort by email completed in {duration:.6f} seconds")

    def test_sort_students_by_marks(self):
        sm = self.student_mgr
        for i, student in enumerate(sm.students.values()):
            student.grade = i % 100

        start = time.time()
        sorted_students = sm.sort_students(key="grade", reverse=True)
        duration = time.time() - start

        self.assertEqual(sorted_students[0].grade, max([s.grade for s in sm.students.values()]))
        print(f"\nSort by grade completed in {duration:.6f} seconds")

    def test_add_modify_delete_course(self):
        cm = self.course_mgr
        cid = cm.add_course("CS101", "Intro to Programming")
        self.assertIn(cid, cm.courses)

        cm.modify_course(cid, name="CS101X")
        self.assertEqual(cm.courses[cid].name, "CS101X")

        cm.delete_course(cid)
        self.assertNotIn(cid, cm.courses)

    def test_add_modify_delete_professor(self):
        pm = self.prof_mgr
        pid = pm.add_professor("Dr. Smith", "smith@univ.edu")
        self.assertIn(pid, pm.professors)

        pm.modify_professor(pid, name="Dr. John Smith")
        self.assertEqual(pm.professors[pid].name, "Dr. John Smith")

        pm.delete_professor(pid)
        self.assertNotIn(pid, pm.professors)

if __name__ == '__main__':
    unittest.main()
