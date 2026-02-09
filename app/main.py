from app.storage import load_grades
from app.ui import show_menu, ask_choice, show_grades
from app.logic import add_grade, remove_grade, show_stats, sort_by_grade


def main() -> None:
    grades = load_grades()

    while True:
        show_menu()
        choice = ask_choice()

        if choice == "1":
            show_grades(grades)

        elif choice == "2":
            add_grade(grades)

        elif choice == "3":
            remove_grade(grades)

        elif choice == "4":
            show_stats(grades)

        elif choice == "5":
            sort_by_grade(grades)

        elif choice == "6":
            print("Au revoir")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()