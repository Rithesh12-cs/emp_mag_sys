from emp.operations import add_emp, delete, display, search, update
from emp.validations import (
    validate_dept,
    validate_id,
    validate_name,
    validate_salary,
)


def display_menu():
    print("EMPLOYEE MANAGEMENT SYSTEM")
    print("1. DISPLAY EMPLOYEES")
    print("2. ADD EMPLOYEE")
    print("3. SEARCH EMPLOYEE")
    print("4. UPDATE EMPLOYEE")
    print("5. DELETE EMPLOYEE")
    print("6. EXIT")


def get_employee_id():
    try:
        emp_id = int(input("Enter Employee ID: ").strip())
    except ValueError:
        print("Invalid employee ID")
        return None

    if not validate_id(emp_id):
        print("Invalid employee ID")
        return None
    return emp_id


def get_employee_details():
    emp_id = get_employee_id()
    if emp_id is None:
        return None

    emp_name = input("Enter Employee name: ").strip()
    department = input("Enter Department: ").strip()

    try:
        salary = float(input("Enter Salary: ").strip())
    except ValueError:
        print("Invalid salary")
        return None

    if not validate_name(emp_name):
        print("Invalid employee name")
        return None
    if not validate_dept(department):
        print("Invalid department")
        return None
    if not validate_salary(salary):
        print("Invalid salary")
        return None

    return emp_id, emp_name, department, salary


def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            employees = display()
            if not employees:
                print("No employees found")
            else:
                for employee in employees:
                    print(employee)

        elif choice == "2":
            details = get_employee_details()
            if details is None:
                continue

            emp_id, emp_name, department, salary = details
            if search(emp_id) != "ID not Found":
                print("Employee ID already exists")
                continue

            add_emp({
                "id": emp_id,
                "name": emp_name,
                "dept": department,
                "sal": salary,
            })
            print("Employee Added Successfully")

        elif choice == "3":
            emp_id = get_employee_id()
            if emp_id is not None:
                print(search(emp_id))

        elif choice == "4":
            emp_id = get_employee_id()
            if emp_id is None:
                continue

            emp_name = input("Enter New Employee name: ").strip()
            department = input("Enter New Department: ").strip()

            try:
                salary = float(input("Enter New Salary: ").strip())
            except ValueError:
                print("Invalid salary")
                continue

            if not validate_name(emp_name):
                print("Invalid employee name")
            elif not validate_dept(department):
                print("Invalid department")
            elif not validate_salary(salary):
                print("Invalid salary")
            else:
                print(update(emp_id, emp_name, department, salary))

        elif choice == "5":
            emp_id = get_employee_id()
            if emp_id is not None:
                print(delete(emp_id))

        elif choice == "6":
            print("Exiting Employee Management System")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()

