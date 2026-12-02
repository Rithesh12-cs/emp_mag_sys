from utils.file_handlers import DATA_FILE, load_employees, save_employees


emp = load_employees(DATA_FILE)


def display():
    return emp


def add_emp(new_emp):
    emp.append(new_emp)
    save_employees(emp, DATA_FILE)
    return emp


def search(empid):
    for employee in emp:
        if empid == employee["id"]:
            return (
                employee["id"],
                employee["name"],
                employee["dept"],
                employee["sal"],
            )

    return "ID not Found"


def update(empid, name, department, salary):
    for employee in emp:
        if empid == employee["id"]:
            employee["name"] = name
            employee["dept"] = department
            employee["sal"] = salary
            save_employees(emp, DATA_FILE)
            return "Updated Successfully"

    return "ID not Found"


def delete(empid):
    for index, employee in enumerate(emp):
        if empid == employee["id"]:
            emp.pop(index)
            save_employees(emp, DATA_FILE)
            return "Deleted Successfully"

    return "ID not Found"