import pytest
import json
from emp import operations


@pytest.fixture
def setup_operations(tmp_path, monkeypatch):
    emp_file = tmp_path / "emps.json"
    initial_employees = [
        {"id": 101, "name": "Ram", "dept": "HR", "sal": 450000},
        {"id": 102, "name": "Hari Kumar", "dept": "IT", "sal": 600000},
    ]

    with emp_file.open("w", encoding="utf-8") as file:
        json.dump(initial_employees, file, indent=4)

    monkeypatch.setattr(
        operations,
        "DATA_FILE",
        emp_file,
    )
    monkeypatch.setattr(
        operations,
        "emp",
        json.loads(emp_file.read_text(encoding="utf-8")),
    )

    yield operations, emp_file


class TestOperations:

    def test_add_emp(self, setup_operations):

        operations, emp_file = setup_operations

        new_emp = {
            "id": 103,
            "name": "Varun",
            "dept": "Finance",
            "sal": 50000
        }

        result = operations.add_emp(new_emp)

        assert len(result) == 3
        assert result[2]["name"] == "Varun"

    def test_search(self, setup_operations):

        operations, emp_file = setup_operations

        result = operations.search(101)

        assert result == (101, "Ram", "HR", 450000)

    def test_update(self, setup_operations):

        operations, emp_file = setup_operations

        result = operations.update(
            101, "Rahul", "Finance", 60000
        )

        assert result == "Updated Successfully"

        with open(emp_file, "r") as file:
            employees = json.load(file)

        assert employees[0]["name"] == "Rahul"
        assert employees[0]["dept"] == "Finance"
        assert employees[0]["sal"] == 60000

    def test_delete(self, setup_operations):

        operations, emp_file = setup_operations

        result = operations.delete(101)

        assert result == "Deleted Successfully"

        with open(emp_file, "r") as file:
            employees = json.load(file)

        assert len(employees) == 1
        assert employees[0]["id"] == 102

        