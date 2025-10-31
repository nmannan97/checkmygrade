from utils import read_csv, write_csv

class Student:
    FILE = 'students.csv'
    FIELDS = ['student_id', 'name', 'email']

    @staticmethod
    def add(student_id, name, email):
        students = read_csv(Student.FILE)
        students.append({'student_id': student_id, 'name': name, 'email': email})
        write_csv(Student.FILE, Student.FIELDS, students)

    @staticmethod
    def list():
        return read_csv(Student.FILE)

    @staticmethod
    def delete(student_id):
        students = read_csv(Student.FILE)
        updated = [s for s in students if s['student_id'] != student_id]
        write_csv(Student.FILE, Student.FIELDS, updated)

