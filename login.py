from utils import read_csv, write_csv, encode_password

class LoginUser:
    FILE = 'login.csv'
    FIELDS = ['username', 'password']

    @staticmethod
    def register(username, password):
        data = read_csv(LoginUser.FILE)
        data.append({'username': username, 'password': encode_password(password)})
        write_csv(LoginUser.FILE, LoginUser.FIELDS, data)

    @staticmethod
    def authenticate(username, password):
        data = read_csv(LoginUser.FILE)
        encoded = encode_password(password)
        return any(u['username'] == username and u['password'] == encoded for u in data)