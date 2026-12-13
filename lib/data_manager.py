
import json
import os


class DataManager:
    def __init__(self, filename="data/bookstore.json"):
        self.filename = filename

    def save_data(self, data):
        os.makedirs(os.path.dirname(self.filename), exist_ok=True)

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if not os.path.exists(self.filename):
            return {}

        with open(self.filename, "r") as file:
            return json.load(file)
