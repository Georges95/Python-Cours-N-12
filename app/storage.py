import json
from pathlib import Path


DATA_FILE = Path("data/grades.json")


def load_grades() -> list[dict]:
    if not DATA_FILE.exists():
        return []

    try:
        text = DATA_FILE.read_text(encoding="utf-8")
        data = json.loads(text)

        if not isinstance(data, list):
            return []

        grades: list[dict] = []

        for item in data:
            if isinstance(item, dict):
                name = str(item.get("name", "")).strip()
                grade = item.get("grade", None)

                if name == "":
                    continue

                if isinstance(grade, int) or isinstance(grade, float):
                    grades.append({"name": name, "grade": float(grade)})

        return grades

    except Exception:
        return []


def save_grades(grades: list[dict]) -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    DATA_FILE.write_text(
        json.dumps(grades, ensure_ascii=False, indent=2),
        encoding="utf-8"
        )