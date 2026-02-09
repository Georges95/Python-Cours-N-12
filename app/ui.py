def show_menu() -> None:
    print()
    print("=== MENU NOTES (PRO) ===")
    print("1 - Voir les notes")
    print("2 - Ajouter une note")
    print("3 - Supprimer une note")
    print("4 - Statistiques")
    print("5 - Trier par note")
    print("6 - Quitter")


def ask_choice() -> str:
    return input("Choix : ").strip()


def show_grades(grades: list[dict]) -> None:
    print()
    print("=== Notes ===")

    if len(grades) == 0:
        print("Aucune note enregistrée.")
        return

    for i, g in enumerate(grades):
        print(f"{i} - {g['name']} : {g['grade']}/20")


def show_message(message: str) -> None:
    print(message)