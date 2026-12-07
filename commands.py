
from datetime import datetime, date

def _birthday_in_year(birthday_date, year):
    try:
        return birthday_date.replace(year=year)
    except ValueError:
        # 29 лютого у невисокосному році
        return date(year, 2, 28)

def get_next_birthday(birthday):
    today = date.today()
    birthday_date = datetime.strptime(
        birthday, "%d.%m.%Y"
    ).date()

    next_birthday = _birthday_in_year(
        birthday_date, today.year
    )

    if next_birthday < today:
        next_birthday = _birthday_in_year(
            birthday_date, today.year + 1
        )

    return (next_birthday - today).days

def get_age(birthday):
    today = date.today()
    birthday_date = datetime.strptime(
        birthday, "%d.%m.%Y"
    ).date()

    next_birthday = _birthday_in_year(
        birthday_date, today.year
    )

    if next_birthday < today:
        next_birthday = _birthday_in_year(
            birthday_date, today.year + 1
        )

    return next_birthday.year - birthday_date.year


def do_reminders(people, argument=""):
    print("\n===== BIRTHDAY REMINDERS =====")

    if not people:
        print("Your birthday list is empty!")
        return True

    found = False

    for person in people:
        days_left = get_next_birthday(person["birthday"])

        if days_left <= 10:
            if days_left == 0:
                print(f"🎉 TODAY is {person['name']}'s birthday!")
            elif days_left == 1:
                print(f"🔔 TOMORROW is {person['name']}'s birthday!")
            else:
                print(f"🎂 {person['name']} — birthday in {days_left} days!")

            found = True

    if not found:
        print("No birthdays in the next 10 days!")

    print("==============================\n")
    return True


def validate_date(date_string):
    try:
        datetime.strptime(date_string, "%d.%m.%Y")
        return True
    except ValueError:
        return False
