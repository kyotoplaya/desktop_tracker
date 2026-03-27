import sqlite3
import json


class App:
    def __init__(self, name):
        self.name = name
        self.peaks = []

    def __str__(self):
        return f"{self.name} \t {self.peaks}"


class GraphWorker():

    def __init__(self):
        self.DB_PATH = "/home/kyoto/Projects/Python/dayli_launcher/time_data.db"
        self.initialize_table()

        self.apps = {}

    def initialize_table(self):
        with sqlite3.connect(self.DB_PATH) as conn:
            cursor = conn.cursor()

            cursor.execute('''
            CREATE TABLE IF NOT EXISTS timedata (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            json TEXT NOT NULL
            )
            ''')

    def save_json(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = f.read()
        except FileNotFoundError:
            return

        try:
            with sqlite3.connect(self.DB_PATH) as conn:
                cursor = conn.cursor()

                cursor.execute(
                    'INSERT INTO timedata (json) VALUES (?)', (data,))
        except Exception as e:
            print("Error!", e)
            return

    def load_apps(self):

        try:
            with sqlite3.connect(self.DB_PATH) as conn:
                cursor = conn.cursor()

                results = cursor.execute(
                    'SELECT json FROM timedata').fetchall()
        except Exception as e:
            print("Error!", e)
            return

        for data in results:
            time_data = data[0]  # Вытаскиваем текст из кортежа

            json_data = json.loads(time_data)

            for key in json_data:
                name = json_data[key]['name']
                app_time = json_data[key]["time"]

                if app_time == 0:
                    continue


                if name not in self.apps:
                    self.apps[name] = App(name)

                self.apps[name].peaks.append(app_time)


    def draw_plots(self):
        HEIGHT = 10
        WIDTH = 10

        print()

        for app in self.apps.values():

            if len(app.peaks) == 0:
                continue

            arr_for_plot = app.peaks[-10:]

            plot = [[' '] * WIDTH for i in range(HEIGHT)]

            max_value = max(arr_for_plot)  # пик графика

            if max_value == 0:
                continue

            # типо если максимально значение 10.000 то шаг равен 1000
            step = max(1, max_value // HEIGHT)

            column = 0

            for value in arr_for_plot:
                row = int(value / max_value * (HEIGHT - 1))

                plot[row][column] = '+'
                column += 1

            plot.reverse()

            mv_len = len(str(max_value))

            for i in range(HEIGHT):

                if i == 0:
                    print(max_value, end='    ')
                else:
                    indent = 4 + mv_len - len(str((i-HEIGHT)*-1*step))
                    ordinate = (i-HEIGHT)*-1*step
                    print(ordinate, end=' ' * indent)

                for j in range(WIDTH):
                    print(plot[i][j], end='    ')

                print()

            border_len = indent * (WIDTH + 1) - len(app.name)
            print('-' * border_len, app.name, sep='')

            print()
            print()


