from utils import read_csv, write_csv

class Course:
    FILE = 'courses.csv'
    FIELDS = ['course_id', 'title', 'professor_id']

    @staticmethod
    def add(course_id, title, professor_id):
        data = read_csv(Course.FILE)
        data.append({'course_id': course_id, 'title': title, 'professor_id': professor_id})
        write_csv(Course.FILE, Course.FIELDS, data)

    @staticmethod
    def list():
        return read_csv(Course.FILE)
