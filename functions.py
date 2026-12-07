
import json

FILEPATH = "people.json"


def get_people():
    with open(FILEPATH, "r", encoding="utf-8") as file:
        return json.load(file)


def write_people(people):
    with open(FILEPATH, "w", encoding="utf-8") as file:
        json.dump(people, file, ensure_ascii=False, indent=4)
