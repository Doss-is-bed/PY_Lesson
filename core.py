"""People-list logic without input()/print(), used by the web version."""
import functions
from commands import get_age, get_next_birthday, validate_date

REMINDER_DAYS = 10


def _clean(name, birthday, nickname, description):
    name = name.strip()
    birthday = birthday.strip()
    if not name:
        raise ValueError("Name cannot be empty!")
    if not validate_date(birthday):
        raise ValueError("Wrong date! Use DD.MM.YYYY")
    return {
        "name": name,
        "birthday": birthday,
        "nickname": nickname.strip(),
        "description": description.strip(),
    }


def add_person(people, name, birthday, nickname="", description=""):
    """Додає людину і зберігає список; повертає None."""
    people.append(_clean(name, birthday, nickname, description))
    functions.write_people(people)


def edit_person(people, number, name, birthday, nickname="", description=""):
    """Замінює дані людини за номером від 1; повертає None."""
    if number < 1 or number > len(people):
        raise IndexError
    people[number - 1] = _clean(name, birthday, nickname, description)
    functions.write_people(people)


def delete_person(people, number):
    """Видаляє людину за номером від 1 і повертає її ім'я."""
    if number < 1 or number > len(people):
        raise IndexError
    removed = people.pop(number - 1)
    functions.write_people(people)
    return removed["name"]


def sorted_people(people, query=""):
    """Повертає [(номер від 1, людина, днів до ДН, вік)] за найближчим ДН.

    Номер — позиція у файлі, тому редагування/видалення не плутається
    після сортування чи пошуку.
    """
    query = query.strip().lower()
    result = []
    for number, person in enumerate(people, start=1):
        if query and query not in person["name"].lower() and query not in (
            person.get("nickname", "").lower()
        ):
            continue
        result.append(
            (
                number,
                person,
                get_next_birthday(person["birthday"]),
                get_age(person["birthday"]),
            )
        )
    result.sort(key=lambda item: item[2])
    return result


def upcoming(people, days=REMINDER_DAYS):
    """Люди, у яких ДН протягом найближчих `days` днів."""
    return [item for item in sorted_people(people) if item[2] <= days]
