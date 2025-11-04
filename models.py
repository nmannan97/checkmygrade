# models.py
from utils import read_csv, write_csv, encrypt, decrypt
from typing import List, Dict, Optional

class Student:
    FILE = "students.csv"
    FIELDS = ["student_id", "first_name", "last_name", "email_address", "course_id", "grade", "marks"]

    @staticmethod
    def all() -> List[Dict[str, str]]:
        return read_csv(Student.FILE)

    @staticmethod
    def add(student_id, first_name, last_name, email_address, course_id="", grade="", marks=""):
        rows = Student.all()
        # enforce unique id
        if any(r["student_id"] == student_id for r in rows):
            raise ValueError("student_id must be unique")
        rows.append({
            "student_id": student_id,
            "first_name": first_name,
            "last_name": last_name,
            "email_address": email_address,
            "course_id": course_id,
            "grade": grade,
            "marks": marks
        })
        write_csv(Student.FILE, Student.FIELDS, rows)

    @staticmethod
    def delete(student_id: str):
        rows = Student.all()
        rows = [r for r in rows if r["student_id"] != student_id]
        write_csv(Student.FILE, Student.FIELDS, rows)

    @staticmethod
    def update(student_id: str, **kwargs):
        rows = Student.all()
        updated = False
        for r in rows:
            if r["student_id"] == student_id:
                for k, v in kwargs.items():
                    if k in r and v is not None:
                        r[k] = str(v)
                updated = True
        if not updated:
            raise ValueError("student not found")
        write_csv(Student.FILE, Student.FIELDS, rows)

    @staticmethod
    def search_by_email(email: str) -> List[Dict[str, str]]:
        return [r for r in Student.all() if r["email_address"] == email]

    @staticmethod
    def sort_by(field: str, reverse: bool = False) -> List[Dict[str, str]]:
        rows = Student.all()
        return sorted(rows, key=lambda r: (r.get(field) or ""), reverse=reverse)


class Course:
    FILE = "courses.csv"
    FIELDS = ["course_id", "course_name", "description", "credits"]

    @staticmethod
    def all():
        return read_csv(Course.FILE)

    @staticmethod
    def add(course_id, course_name, description="", credits="3"):
        rows = Course.all()
        if any(r["course_id"] == course_id for r in rows):
            raise ValueError("course_id must be unique")
        rows.append({
            "course_id": course_id,
            "course_name": course_name,
            "description": description,
            "credits": credits
        })
        write_csv(Course.FILE, Course.FIELDS, rows)

    @staticmethod
    def delete(course_id):
        rows = Course.all()
        rows = [r for r in rows if r["course_id"] != course_id]
        write_csv(Course.FILE, Course.FIELDS, rows)

    @staticmethod
    def update(course_id, **kwargs):
        rows = Course.all()
        changed = False
        for r in rows:
            if r["course_id"] == course_id:
                for k, v in kwargs.items():
                    if k in r and v is not None:
                        r[k] = str(v)
                changed = True
        if not changed:
            raise ValueError("course not found")
        write_csv(Course.FILE, Course.FIELDS, rows)


class Professor:
    FILE = "professors.csv"
    FIELDS = ["professor_id", "name", "email_address", "rank", "course_id"]

    @staticmethod
    def all():
        return read_csv(Professor.FILE)

    @staticmethod
    def add(professor_id, name, email_address, rank="", course_id=""):
        rows = Professor.all()
        if any(r["professor_id"] == professor_id for r in rows):
            raise ValueError("professor_id must be unique")
        rows.append({
            "professor_id": professor_id,
            "name": name,
            "email_address": email_address,
            "rank": rank,
            "course_id": course_id
        })
        write_csv(Professor.FILE, Professor.FIELDS, rows)

    @staticmethod
    def delete(professor_id):
        rows = Professor.all()
        rows = [r for r in rows if r["professor_id"] != professor_id]
        write_csv(Professor.FILE, Professor.FIELDS, rows)

    @staticmethod
    def update(professor_id, **kwargs):
        rows = Professor.all()
        updated = False
        for r in rows:
            if r["professor_id"] == professor_id:
                for k, v in kwargs.items():
                    if k in r and v is not None:
                        r[k] = str(v)
                updated = True
        if not updated:
            raise ValueError("professor not found")
        write_csv(Professor.FILE, Professor.FIELDS, rows)


class LoginUser:
    FILE = "login.csv"
    FIELDS = ["user_id", "password", "role"]

    @staticmethod
    def all():
        return read_csv(LoginUser.FILE)

    @staticmethod
    def add(user_id, password, role="student"):
        rows = LoginUser.all()
        if any(r["user_id"] == user_id for r in rows):
            raise ValueError("user_id must be unique")
        rows.append({
            "user_id": user_id,
            "password": encrypt(password),
            "role": role
        })
        write_csv(LoginUser.FILE, LoginUser.FIELDS, rows)

    @staticmethod
    def authenticate(user_id, password) -> bool:
        rows = LoginUser.all()
        for r in rows:
            if r["user_id"] == user_id:
                return decrypt(r["password"]) == password
        return False
