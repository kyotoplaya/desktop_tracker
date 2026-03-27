from weather import Weather
from graph_worker import GraphWorker
import json
from datetime import date, timedelta
import os

DATA_PATH = f"/home/kyoto/Projects/Python/dayli_launcher/{date.today() - timedelta(days=1)}.json"


def main():
    print_all_data()


def delete_data():
    try:
        os.remove(DATA_PATH)
    except FileNotFoundError:
        return
    except OSError:
        return

def format_time(time):
    minutes, seconds = divmod(time, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}"


def print_time_data():

    try:
        with open(DATA_PATH, "r", encoding="utf-8") as f:
            data = json.loads(f.read())
    except FileNotFoundError:
        return

    print("\t\tСтатистика за вчера:")

    for key in data:
        formated_time = format_time(int(data[key]["time"]))

        print(f"\t{data[key]['name']:<12} \t ------- \t {formated_time}")
    
    delete_data()


def print_all_data():
    weather = Weather()
    weather.print_weather()

    print_time_data()

    g = GraphWorker()
    g.load_apps()
    g.draw_plots()


    input("\n\nНажмите любую клавишу...")


if __name__ == "__main__":
    main()
