import sqlite3


class Database:
    db_name = "app_data.db"

    @classmethod
    def initialize_db(cls):
        with sqlite3.connect(cls.db_name) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS employee (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    department TEXT NOT NULL,
                    salary INTEGER NOT NULL
                )
            """)
            conn.commit()

    @classmethod
    def add_employee(cls, first_name, last_name, age, department, salary):
        with sqlite3.connect(cls.db_name) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO employee
                (first_name, last_name, age, department, salary)
                VALUES (?, ?, ?, ?, ?)
            """, (first_name, last_name, age, department, salary))

            conn.commit()

            return cursor.lastrowid

    @classmethod
    def update_employee(cls, emp_id, department):
        with sqlite3.connect(cls.db_name) as conn:
            conn.execute("""
                UPDATE employee
                SET department = ?
                WHERE id = ?
            """, (department, emp_id))

            conn.commit()

    @classmethod
    def delete_employee(cls, emp_id):
        with sqlite3.connect(cls.db_name) as conn:
            conn.execute("""
                DELETE FROM employee
                WHERE id = ?
            """, (emp_id,))

            conn.commit()

    @classmethod
    def get_all_employees(cls):
        with sqlite3.connect(cls.db_name) as conn:
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM employee")

            return cursor.fetchall()

    @classmethod
    def get_employee(cls, emp_id):
        with sqlite3.connect(cls.db_name) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT * FROM employee
                WHERE id = ?
            """, (emp_id,))

            return cursor.fetchone()

class Employee:
    shared_list = []

    def __init__(self, first_name, last_name, age, department, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.department = department
        self.salary = salary

        # Insert into database
        self.id = Database.add_employee(
            first_name,
            last_name,
            age,
            department,
            salary
        )

        # Add object to shared list
        Employee.shared_list.append(self)

    def transfer(self, new_department):
        self.department = new_department

        Database.update_employee(
            self.id,
            new_department
        )

    def fire(self):
        if self in Employee.shared_list:
            Employee.shared_list.remove(self)

        Database.delete_employee(self.id)

    def show(self):
        print(f"""
ID: {self.id}
Name: {self.first_name} {self.last_name}
Age: {self.age}
Department: {self.department}
Salary: {self.salary}
""")

    @classmethod
    def list_employees(cls):
        employees = Database.get_all_employees()

        print("\nEmployees in Database:\n")

        for emp in employees:
            print(
                f"ID: {emp[0]}, "
                f"Name: {emp[1]} {emp[2]}, "
                f"Age: {emp[3]}, "
                f"Department: {emp[4]}, "
                f"Salary: {emp[5]}"
            )


# Initialize database
Database.initialize_db()

# Create employees
e1 = Employee("John", "Doe", 30, "HR", 50000)
e2 = Employee("Jane", "Smith", 25, "Sales", 60000)

# Show one employee
e1.show()

# Transfer employee
e1.transfer("IT")

# Print all employees from DB
Employee.list_employees()

# Fire employee
e2.fire()

print("\nAfter firing Jane:")
Employee.list_employees()


    class Manager(Employee):

    def __init__(
        self,
        first_name,
        last_name,
        age,
        department,
        salary,
        managed_department
    ):
        
        super().__init__(
            first_name,
            last_name,
            age,
            department,
            salary
        )

        self.managed_department = managed_department

    def show(self):
        print("\nManager Information")
        print(f"ID: {self.id}")
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")
        print(f"Managed Department: {self.managed_department}")
        print("Salary: Confidential")
        

   Database.initialize_db()

while True:

    print("\n========== MENU ==========")
    print("add      -> Add Employee/Manager")
    print("list     -> List Employees")
    print("show     -> Show Employee Data")
    print("transfer -> Transfer Employee")
    print("fire     -> Fire Employee")
    print("q        -> Quit")
    print("==========================")

    choice = input("Enter choice: ").lower()

    # ADD
    if choice == "add":

        role = input(
            "Press 'e' for Employee or 'm' for Manager: "
        ).lower()

        first_name = input("First Name: ")
        last_name = input("Last Name: ")
        age = int(input("Age: "))
        department = input("Department: ")
        salary = float(input("Salary: "))

        if role == "e":

            Employee(
                first_name,
                last_name,
                age,
                department,
                salary
            )

            print("Employee added successfully.")

        elif role == "m":

            managed_department = input(
                "Managed Department: "
            )

            Manager(
                first_name,
                last_name,
                age,
                department,
                salary,
                managed_department
            )

            print("Manager added successfully.")

        else:
            print("Invalid role.")

    # LIST
    elif choice == "list":
        Employee.list_employees()

    # SHOW
    elif choice == "show":

        if not Employee.employees:
            print("No employees available.")
            continue

        for i, emp in enumerate(Employee.employees, start=1):
            print(f"{i}. {emp.first_name} {emp.last_name}")

        index = int(input("Choose employee number: ")) - 1

        if 0 <= index < len(Employee.employees):
            Employee.employees[index].show()

    # TRANSFER
    elif choice == "transfer":

        if not Employee.employees:
            print("No employees available.")
            continue

        for i, emp in enumerate(Employee.employees, start=1):
            print(f"{i}. {emp.first_name} {emp.last_name}")

        index = int(input("Choose employee number: ")) - 1

        if 0 <= index < len(Employee.employees):

            new_department = input(
                "New Department: "
            )

            Employee.employees[index].transfer(
                new_department
            )

    # FIRE
    elif choice == "fire":

        if not Employee.employees:
            print("No employees available.")
            continue

        for i, emp in enumerate(Employee.employees, start=1):
            print(f"{i}. {emp.first_name} {emp.last_name}")

        index = int(input("Choose employee number: ")) - 1

        if 0 <= index < len(Employee.employees):
            Employee.employees[index].fire()

    # QUIT
    elif choice == "q":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")