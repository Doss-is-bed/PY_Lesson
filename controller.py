import os
import functions
import core


def get_all_people():
    if not os.path.exists(functions.FILEPATH):
        functions.write_people([])
    return functions.get_people()


def create_person(name, birthday, nickname, description):
    people = get_all_people()
    core.add_person(people, name, birthday, nickname, description)


def update_person(number, name, birthday, nickname, description):
    people = get_all_people()
    core.edit_person(people, number, name, birthday, nickname, description)


def remove_person(number):
    people = get_all_people()
    return core.delete_person(people, number)


def list_people(query=""):
    return core.sorted_people(get_all_people(), query)


def get_reminders():
    return core.upcoming(get_all_people())
