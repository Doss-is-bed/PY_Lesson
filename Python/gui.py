
import FreeSimpleGUI as sg
import functions
import commands


def load_table_data():
    people = functions.get_people()

    data = []

    for person in people:
        data.append([
            person["name"],
            person["birthday"],
            person["nickname"]
        ])

    return data


def add_person():
    layout = [
        [sg.Text("Name:")],
        [sg.Input(key="-NAME-")],

        [sg.Text("Birthday (DD.MM.YYYY):")],
        [sg.Input(key="-BIRTHDAY-")],

        [sg.Text("Nickname:")],
        [sg.Input(key="-NICKNAME-")],

        [sg.Text("Description:")],
        [sg.Input(key="-DESCRIPTION-")],

        [sg.Button("Save"), sg.Button("Cancel")]
    ]

    window = sg.Window("Add Person", layout)

    while True:
        event, values = window.read()

        if event in (sg.WIN_CLOSED, "Cancel"):
            break

        if event == "Save":
            name = values["-NAME-"].strip()
            birthday = values["-BIRTHDAY-"].strip()
            nickname = values["-NICKNAME-"].strip()
            description = values["-DESCRIPTION-"].strip()

            if not name:
                sg.popup_error("Name cannot be empty!")
                continue

            if not commands.validate_date(birthday):
                sg.popup_error("Wrong date! Use DD.MM.YYYY")
                continue

            people = functions.get_people()

            person = {
                "name": name,
                "birthday": birthday,
                "nickname": nickname,
                "description": description
            }

            people.append(person)
            functions.write_people(people)

            sg.popup("Person added!")
            break

    window.close()


def delete_person(window, selected_index):
    people = functions.get_people()

    if selected_index < 0 or selected_index >= len(people):
        sg.popup_error("Person not found!")
        return

    person = people[selected_index]

    answer = sg.popup_yes_no(
        f"Are you sure you want to delete {person['name']}?"
    )

    if answer == "Yes":
        people.pop(selected_index)

        functions.write_people(people)

        sg.popup("Person deleted!")

        window["-TABLE-"].update(values=load_table_data())


def edit_person(window, selected_index):
    people = functions.get_people()

    if selected_index < 0 or selected_index >= len(people):
        sg.popup_error("Person not found!")
        return

    person = people[selected_index]

    layout = [
        [sg.Text("Name:")],
        [sg.Input(person["name"], key="-NAME-")],

        [sg.Text("Birthday (DD.MM.YYYY):")],
        [sg.Input(person["birthday"], key="-BIRTHDAY-")],

        [sg.Text("Nickname:")],
        [sg.Input(person["nickname"], key="-NICKNAME-")],

        [sg.Text("Description:")],
        [sg.Input(person["description"], key="-DESCRIPTION-")],

        [sg.Button("Save"), sg.Button("Cancel")]
    ]

    edit_window = sg.Window("Edit Person", layout)

    while True:
        event, values = edit_window.read()

        if event in (sg.WIN_CLOSED, "Cancel"):
            break

        if event == "Save":
            name = values["-NAME-"].strip()
            birthday = values["-BIRTHDAY-"].strip()
            nickname = values["-NICKNAME-"].strip()
            description = values["-DESCRIPTION-"].strip()

            if not name:
                sg.popup_error("Name cannot be empty!")
                continue

            if not commands.validate_date(birthday):
                sg.popup_error("Wrong date! Use DD.MM.YYYY")
                continue

            person["name"] = name
            person["birthday"] = birthday
            person["nickname"] = nickname
            person["description"] = description

            functions.write_people(people)

            sg.popup("Information updated!")
            break

    edit_window.close()

    window["-TABLE-"].update(values=load_table_data())


def search_person():
    layout = [
        [sg.Text("Enter name to search:")],
        [sg.Input(key="-SEARCH-")],
        [sg.Button("Search"), sg.Button("Cancel")]
    ]

    search_window = sg.Window("Search Person", layout)

    while True:
        event, values = search_window.read()

        if event in (sg.WIN_CLOSED, "Cancel"):
            search_window.close()
            return None

        if event == "Search":
            search_name = values["-SEARCH-"].strip().lower()

            if not search_name:
                sg.popup_error("Enter a name!")
                continue

            people = functions.get_people()

            found_indices = [
                index
                for index, person in enumerate(people)
                if search_name in person["name"].lower()
            ]

            found_people = [
                [
                    people[index]["name"],
                    people[index]["birthday"],
                    people[index]["nickname"]
                ]
                for index in found_indices
            ]

            search_window.close()

            if not found_people:
                sg.popup("Person not found!")
                return [], []

            return found_people, found_indices


def show_reminders():
    people = functions.get_people()

    reminders = []

    for person in people:
        days_left = commands.get_next_birthday(
            person["birthday"]
        )

        if days_left <= 10:
            if days_left == 0:
                status = "TODAY!"
            elif days_left == 1:
                status = "TOMORROW!"
            else:
                status = f"In {days_left} days"

            reminders.append([
                person["name"],
                person["birthday"],
                status,
                days_left
            ])

    reminders.sort(key=lambda person: person[3])

    if not reminders:
        sg.popup(
            "No birthdays in the next 10 days!",
            title="Birthday Reminders"
        )
        return

    table_data = [
        reminder[:3]
        for reminder in reminders
    ]

    layout = [
        [
            sg.Text(
                "🎂 Upcoming Birthdays",
                font=("Arial", 18, "bold")
            )
        ],

        [
            sg.Text(
                "Birthdays in the next 10 days:",
                font=("Arial", 11)
            )
        ],

        [
            sg.Table(
                values=table_data,
                headings=[
                    "Name",
                    "Birthday",
                    "When"
                ],
                auto_size_columns=True,
                justification="left",
                num_rows=min(len(table_data), 10),
                expand_x=True,
                key="-REMINDERS-"
            )
        ],

        [sg.Button("Close")]
    ]

    window = sg.Window(
        "Birthday Reminders",
        layout,
        size=(500, 350),
        resizable=True
    )

    while True:
        event, values = window.read()

        if event in (sg.WIN_CLOSED, "Close"):
            break

    window.close()


def main():
    sg.theme("LightBlue3")

    visible_indices = list(
        range(len(functions.get_people()))
    )

    layout = [
        [
            sg.Text(
                "🎂 Birthday Manager",
                font=("Arial", 20, "bold")
            )
        ],

        [sg.Text("Your birthday list:")],

        [
            sg.Table(
                values=load_table_data(),
                headings=[
                    "Name",
                    "Birthday",
                    "Nickname"
                ],
                key="-TABLE-",
                auto_size_columns=True,
                justification="left",
                num_rows=10,
                expand_x=True,
                expand_y=True,
                enable_events=True,
                select_mode=sg.TABLE_SELECT_MODE_BROWSE
            )
        ],

        [
            sg.Button("Add"),
            sg.Button("Edit"),
            sg.Button("Delete"),
            sg.Button("Search"),
            sg.Button("Show All"),
            sg.Button("Reminders"),
            sg.Button("Exit")
        ]
    ]

    window = sg.Window(
        "Birthday Manager",
        layout,
        size=(750, 450),
        resizable=True
    )

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Exit":
            break

        elif event == "Add":
            add_person()

            people = functions.get_people()
            visible_indices = list(range(len(people)))

            window["-TABLE-"].update(
                values=load_table_data()
            )

        elif event == "Delete":
            selected_rows = values["-TABLE-"]

            if not selected_rows:
                sg.popup_error("Select a person first!")
                continue

            row_index = selected_rows[0]
            selected_index = visible_indices[row_index]

            delete_person(window, selected_index)

            people = functions.get_people()
            visible_indices = list(range(len(people)))

        elif event == "Edit":
            selected_rows = values["-TABLE-"]

            if not selected_rows:
                sg.popup_error("Select a person first!")
                continue

            row_index = selected_rows[0]
            selected_index = visible_indices[row_index]

            edit_person(window, selected_index)

            people = functions.get_people()
            visible_indices = list(range(len(people)))

        elif event == "Search":
            results = search_person()

            if results is not None:
                table_data, visible_indices = results

                window["-TABLE-"].update(
                    values=table_data
                )

        elif event == "Show All":
            people = functions.get_people()

            visible_indices = list(range(len(people)))

            window["-TABLE-"].update(
                values=load_table_data()
            )

        elif event == "Reminders":
            show_reminders()

    window.close()


if __name__ == "__main__":
    main()
