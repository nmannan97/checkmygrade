from utils import read_csv, write_csv

class Professor:
    FILE = 'professors.csv'
    FIELDS = ['professor_id', 'name', 'department']

    @staticmethod
    def add(professor_id, name, department):
        data = read_csv(Professor.FILE)
        data.append({'professor_id': professor_id, 'name': name, 'department': department})
        write_csv(Professor.FILE, Professor.FIELDS, data)

    @staticmethod
    def list():
        return read_csv(Professor.FILE)