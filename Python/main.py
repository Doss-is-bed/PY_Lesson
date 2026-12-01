
import os
import functions
import commands
import main_commands


def main():
    if not os.path.exists(functions.FILEPATH):
        functions.write_people([])

    people = functions.get_people()
    commands.do_reminders(people)

    while True:
        print(
            "Choose option:",
            "1. Add",
            "2. Show",
            "3. Serch",
            "4. Edit",
            "5. Delet",
            "6. Exit",
            sep="\n",
        )

        user_action = input("Choose: ")

        if not main_commands.dispatch(people, user_action):
            break


if __name__ == "__main__":
    main()
