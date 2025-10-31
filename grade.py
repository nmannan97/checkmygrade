from utils import read_csv, write_csv

class Grade:
    FILE = 'grades.csv'
    FIELDS = ['student_id', 'course_id', 'grade']

    @staticmethod
    def add(student_id, course_id, grade):
        data = read_csv(Grade.FILE)
        data.append({'student_id': student_id, 'course_id': course_id, 'grade': grade})
        write_csv(Grade.FILE, Grade.FIELDS, data)

    @staticmethod
    def list():
        return read_csv(Grade.FILE)

    @staticmethod
    def average(student_id):
        grades = [int(g['grade']) for g in read_csv(Grade.FILE) if g['student_id'] == student_id]
        return sum(grades) / len(grades) if grades else 0

    @staticmethod
    def median(student_id):
        grades = sorted([int(g['grade']) for g in read_csv(Grade.FILE) if g['student_id'] == student_id])
        n = len(grades)
        if n == 0:
            return 0
        if n % 2 == 1:
            return grades[n // 2]
        return (grades[n // 2 - 1] + grades[n // 2]) / 2
