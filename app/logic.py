from app.storage import save_grades
from app.utils import ask_float, ask_int
from app.ui import show_grades


def add_grade(grades: list[dict]) -> None:
    print()
    name = input("Nom : ").strip()

    if name == "":
        print("Nom vide, ajout annulé.")
        return

    grade = ask_float("Note sur 20 : ")

    if grade < 0 or grade > 20:
        print("Erreur : note doit être entre 0 et 20.")
        return

    grades.append({"name": name, "grade": grade})
    save_grades(grades)
    print("Note ajoutée ✅")


def remove_grade(grades: list[dict]) -> None:
    print()
    if len(grades) == 0:
        print("Aucune note à supprimer.")
        return

    show_grades(grades)

    index = ask_int("Index à supprimer : ")

    if index < 0 or index >= len(grades):
        print("Erreur : index hors limite.")
        return

    removed = grades.pop(index)
    save_grades(grades)
    print(f"Note supprimée ✅ : {removed['name']} ({removed['grade']}/20)")


def show_stats(grades: list[dict]) -> None:
    print()
    print("=== Statistiques ===")

    if len(grades) == 0:
        print("Aucune note, stats impossibles.")
        return

    values = [g["grade"] for g in grades]

    avg = sum(values) / len(values)
    best = max(values)
    worst = min(values)

    print(f"Moyenne : {avg:.2f}/20")
    print(f"Meilleure note : {best:.2f}/20")
    print(f"Pire note : {worst:.2f}/20")


def sort_by_grade(grades: list[dict]) -> None:
    grades.sort(key=lambda g: g["grade"], reverse=True)
    save_grades(grades)
    print("Tri effectué ✅ (meilleurs en premier)")