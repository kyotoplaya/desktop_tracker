from time import sleep
import os
import json
from datetime import date


class App:
    def __init__(self, name):
        self.name = name
        self.time = 0

    def to_dict(self):
        return {
            "name": self.name,
            "time": self.time
        }


class Tracker:
    def __init__(self):
        self.SAVE_INTERVAL = 60
        self.FILE_PATH = f"/home/kyoto/Projects/Python/dayli_launcher/{str(date.today())}.json"
        self.SLEEP_TIME = 1

        self.apps = {
            "codium": App("codium"),
            "chrome": App("chrome"),
            "java": App("minecraft")
        }

        self.check_day_update()

    def check_day_update(self):
        try:
            with open(self.FILE_PATH, "r", encoding="utf-8") as f:
                try:
                    raw_json = json.loads(f.read())
                except json.JSONDecodeError:
                    return
        except FileNotFoundError:
            return

        for key in raw_json:
            self.apps[key].time = int(raw_json[key].get("time", 0))

    def save(self):
        data = {
            key: app.to_dict()
            for key, app in self.apps.items()
        }

        with open(self.FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def watch(self):
        save_counter = 0

        try:

            while True:

                sleep(self.SLEEP_TIME)
                pids = os.listdir("/proc")
                active = set()

                for directory in filter(str.isdigit, pids):
                    try:
                        with open(f"/proc/{directory}/comm", "r", encoding="utf-8") as f:
                            name = f.read().strip()
                    except FileNotFoundError:
                        continue

                    if name in self.apps:
                        active.add(name)

                for name in active:
                    self.apps[name].time += self.SLEEP_TIME

                save_counter += 1

                # for app in self.apps.values():
                #     print(app)

                if save_counter > self.SAVE_INTERVAL:
                    self.save()
                    save_counter = 0

        except KeyboardInterrupt:
            self.save()


track = Tracker()
track.watch()
