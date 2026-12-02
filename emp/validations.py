def validate_id(emp_id):
    return (
        isinstance(emp_id, int)
        and not isinstance(emp_id, bool)
        and emp_id > 0
    )
def validate_name(emp_name):
    return (
        isinstance(emp_name, str)
        and len(emp_name.strip()) > 0
    )
def validate_dept(emp_dept):
    return (
        isinstance(emp_dept, str)
        and len(emp_dept.strip()) > 0
    )
def validate_salary(emp_salary):
    return (
        isinstance(emp_salary, (int, float))
        and not isinstance(emp_salary, bool)
        and emp_salary > 0
    )
def validate_employee(employee):
    errors = []
    if not isinstance(employee, dict):
        return ["Employee must be a dictionary"]

    if "id" not in employee:
        errors.append("id is required")
    if "name" not in employee:
        errors.append("name is required")

    department = employee.get("department", employee.get("dept"))
    salary = employee.get("salary", employee.get("sal"))

    if department is None:
        errors.append("department is required")
    if salary is None:
        errors.append("salary is required")

    if "id" in employee and not validate_id(employee["id"]):
        errors.append("Invalid employee ID")
    if "name" in employee and not validate_name(employee["name"]):
        errors.append("Invalid employee name")
    if department is not None and not validate_dept(department):
        errors.append("Invalid department")
    if salary is not None and not validate_salary(salary):
        errors.append("Invalid salary")
    return errors