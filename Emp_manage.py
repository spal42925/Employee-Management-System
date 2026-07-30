import csv
import os

DATA_FILE = "employees.csv"
FIELDNAMES = ["id", "name", "department", "designation", "salary", "email"]


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


class Employee:
    def __init__(self, emp_id, name, department, designation, salary, email):
        self.id = str(emp_id)
        self.name = name
        self.department = department
        self.designation = designation
        self.salary = str(salary)
        self.email = email

    def to_row(self):
        return {
            "id": self.id,
            "name": self.name,
            "department": self.department,
            "designation": self.designation,
            "salary": self.salary,
            "email": self.email,
        }

    def __str__(self):
        return (
            f"ID:{self.id} | Name: {self.name} | Dept:{self.department} | "
            f"Designation: {self.designation} | Salary:{self.salary} | Email:{self.email}"
        )


class EmployeeManager:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        self.employees = []
        self.load_data()

    def load_data(self):
        self.employees = []
        if not os.path.exists(self.data_file):
            return
        with open(self.data_file, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.employees.append(
                    Employee(
                        row["id"],
                        row["name"],
                        row["department"],
                        row["designation"],
                        row["salary"],
                        row["email"],
                    )
                )

    def save_data(self):
        with open(self.data_file, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
            for emp in self.employees:
                writer.writerow(emp.to_row())

    def generate_id(self):
        if not self.employees:
            return "1"
        return str(max(int(e.id) for e in self.employees) + 1)

    def add_employee(self, name, department, designation, salary, email):
        emp_id = self.generate_id()
        emp = Employee(emp_id, name, department, designation, salary, email)
        self.employees.append(emp)
        self.save_data()
        return emp

    def view_all(self):
        return self.employees

    def find_by_id(self, emp_id):
        for emp in self.employees:
            if emp.id == str(emp_id):
                return emp
            return None

    def find_by_name(self, name):
        name = name.lower()
        return [e for e in self.employees if name in e.name.lower()]

    def update_employee(self, emp_id, **kwargs):
        emp = self.find_by_id(emp_id)
        if not emp:
            return False
        for key, value in kwargs.items():
            if value is not None and value != "" and hasattr(emp, key):
                setattr(emp, key, str(value))
        self.save_data()
        return True

    def delete_employee(self, emp_id):
        emp = self.find_by_id(emp_id)
        if not emp:
            return False
        self.employees.remove(emp)
        self.save_data()
        return True


def print_header(title):
    print("\n" + "=" * 50)
    print(title.center(50))
    print("=" * 50)


def add_employee_flow(manager):
    clear_screen()
    print_header("Add New Employee")
    name = input("Name: ").strip()
    department = input("Department: ").strip()
    designation = input("Designation: ").strip()
    salary = input("Salary: ").strip()
    email = input("Email: ").strip()
    emp = manager.add_employee(name, department, designation, salary, email)
    print(f"\nEmployee added successfully with ID: {emp.id}")
    input("\nPress Enter to continue...")


def view_employees_flow(manager):
    clear_screen()
    print_header("All Employees")
    employees = manager.view_all()
    if not employees:
        print("NO EMPLOYEES FOUND")
    else:
        for emp in employees:
            print(emp)
    input("\nPress Enter to continue...")


def search_employee_flow(manager):
    clear_screen()
    print_header("Search Employee")
    print("1. Search by ID")
    print("2. Search by Name")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        emp_id = input("Enter Employee ID: ").strip()
        emp = manager.find_by_id(emp_id)
        if emp:
            print(emp)
        else:
            print("EMPLOYEE NOT FOUND")
    elif choice == "2":
        name = input("Enter name (or part of name): ").strip()
        results = manager.find_by_name(name)
        if results:
            for emp in results:
                print(emp)

        else:
            print("No matching employees found")
    else:
        print("Invalid choice")
    input("\nPress Enter to continue...")


def update_employee_flow(manager):
    clear_screen()
    print_header("Update Employee")
    emp_id = input("Enter Employee ID to update: ").strip()
    emp = manager.find_by_id(emp_id)
    if not emp:
        print("EMPLOYEE NOT FOUND")
        input("\nPress Enter to continue...")
        return

    print("Leave field to keep current value")
    print(f"Current: {emp}")
    name = input(f"New Name [{emp.name}]: ").strip()
    department = input(f"New Department [{emp.department}]: ").strip()
    designation = input(f"New Designation [{emp.designation}]: ").strip()
    salary = input(f"New Salary [{emp.salary}]: ").strip()
    email = input(f"New Email [{emp.email}]: ").strip()

    manager.update_employee(
        emp_id,
        name=name,
        department=department,
        designation=designation,
        salary=salary,
        email=email,
    )

    print("Employee update sucessfully")
    input("\nPress Enter to continue...")


def delete_employee_flow(manager):
    clear_screen()
    print_header("Delete Employee")
    emp_id = input("Enter Employee ID to delete: ").strip()
    confirm = (
        input(f"Ate you sure you wanr to delete employee {emp_id}? (y/n): ")
        .strip()
        .lower()
    )
    if confirm == "y":
        if manager.delete_employee(emp_id):
            print("Employee deleted successsfully")
        else:
            print("Employee not found")
    else:
        print("Deletion cancelled")
    input("\nPress Enter to continue...")


def main():
    manager = EmployeeManager()

    menu = """
    -----Employee Management system -----
    1. Add Employee
    2. View All Employees
    3. Search Employee
    4. Update Employee
    5. Delete Employee
    6. Exit
    ---------------------------------------
    """

    while True:
        clear_screen()
        print(menu)
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_employee_flow(manager)
        elif choice == "2":
            view_employees_flow(manager)
        elif choice == "3":
            search_employee_flow(manager)
        elif choice == "4":
            update_employee_flow(manager)
        elif choice == "5":
            delete_employee_flow(manager)
        elif choice == "6":
            clear_screen()
            print("GOOD BYE !")
            break
        else:
            input("Invalid choice. Press Enter to try again...")


if __name__ == "__main__":
    main()
