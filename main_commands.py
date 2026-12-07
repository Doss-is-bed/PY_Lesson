
import functions
from commands import (
    validate_date,
    get_age,
    get_next_birthday,
)


def do_add(people, argument=""):
    while True:
        name = input("Add name: ").strip()

        if name:
            break

        print("Name cannot be empty!")

    while True:
        birthday = input("Add date (DD.MM.YYYY): ").strip()

        if validate_date(birthday):
            break

        print("Wrong date! Try again.")

    nickname = input("Add nickname: ")
    description = input("Add description: ")

    person = {
        "name": name,
        "birthday": birthday,
        "nickname": nickname,
        "description": description
    }

    people.append(person)
    functions.write_people(people)

    print("Person added!")
    return True



def do_show(people, argument=""):
    if not people:
        print("The list is empty!")
        return True

    people.sort(
        key=lambda person: get_next_birthday(person["birthday"])
    )

    for index, person in enumerate(people):
        age = get_age(person["birthday"])

        print(
            index + 1,
            person["name"],
            "-",
            person["birthday"],
            "-",
            f"Will turn {age} years old",
            "-",
            person["nickname"],
            ":",
            person["description"]
        )

    return True


    for index, person in enumerate(people):
        age = get_age(person["birthday"])

        print(
            index + 1,
            person["name"],
            "-",
            person["birthday"],
            "-",
            f"Will turn {age} years old",
            "-",
            person["nickname"],
            ":",
            person["description"]
        )

    return True


def do_search(people, argument=""):
    if not people:
        print("The list is empty!")
        return True

    search_name = input("Enter name to search: ").strip().lower()

    found = False

    for person in people:
        if search_name in person["name"].lower():
            print(person["name"], "-", person["birthday"])
            found = True

    if not found:
        print("Person not found!")

    return True


def do_delete(people, argument=""):
    if not people:
        print("The list is empty!")
        return True

    do_show(people)

    try:
        delete_number = int(input("Choose what to delete: "))
    except ValueError:
        print("Please enter a number!")
        return True

    if delete_number < 1 or delete_number > len(people):
        print("Wrong number!")
        return True

    y_n = input("Are you sure? (yes/no): ")

    if y_n.lower() == "yes":
        people.pop(delete_number - 1)
        functions.write_people(people)
        print("Nice job, you murdered them!")
    else:
        print("Deletion cancelled!")

    return True


def do_edit(people, argument=""):
    if not people:
        print("The list is empty!")
        return True

    do_show(people)

    try:
        number = int(input("Choose person number: "))
    except ValueError:
        print("Please enter a number!")
        return True

    if number < 1 or number > len(people):
        print("Wrong number!")
        return True

    person = people[number - 1]

    print("1. Name")
    print("2. Birthday")
    print("3. Nickname")
    print("4. Description")

    choice = input("What do you want to change? ")

    if choice == "1":
        person["name"] = input("New name: ")

    elif choice == "2":
        new_date = input("New birthday date: ")

        if not validate_date(new_date):
            print("Wrong date!")
            return True

        person["birthday"] = new_date

    elif choice == "3":
        person["nickname"] = input("New nickname: ")

    elif choice == "4":
        person["description"] = input("New description: ")

    else:
        print("Wrong choice!")
        return True

    functions.write_people(people)
    print("Information updated!")
    return True


def do_exit(people, argument=""):
    print("Good luck!")
    return False


def dispatch(people, user_action):
    parts = user_action.strip().split(maxsplit=1)

    if not parts:
        print("Choose option.")
        return True

    command = parts[0]
    argument = parts[1] if len(parts) > 1 else ""

    handler = COMMANDS.get(command)

    if handler is None:
        print("Incorrect number :/")
        return True

    return handler(people, argument)


COMMANDS = {
    "1": do_add,
    "2": do_show,
    "3": do_search,
    "4": do_edit,
    "5": do_delete,
    "6": do_exit,
}
