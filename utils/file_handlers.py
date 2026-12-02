import json
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "emps.json"


def load_employees(data_file=None):
    data_file = data_file or DATA_FILE
    try:
        with data_file.open("r", encoding="utf-8") as file:
            employees = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        raise ValueError("Employee Data Not Found")

    if not isinstance(employees, list):
        raise ValueError("Employee Data Not Found")
    return employees



def save_employees(employees, data_file=None):
    data_file = data_file or DATA_FILE
    data_file.parent.mkdir(parents=True, exist_ok=True)
    with data_file.open("w", encoding="utf-8") as file:
        json.dump(employees, file, indent=4)