from database import create_table
from operations import add_employee, view_employees, update_employee, delete_employee

def main():
    create_table()

    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee Salary")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            department = input("Enter Department: ")
            salary = float(input("Enter Salary: "))
            add_employee(name, age, department, salary)
            print("Employee added successfully!")

        elif choice == '2':
            employees = view_employees()
            for emp in employees:
                print(emp)

        elif choice == '3':
            emp_id = int(input("Enter Employee ID: "))
            salary = float(input("Enter New Salary: "))
            update_employee(emp_id, salary)
            print("Employee updated successfully!")

        elif choice == '4':
            emp_id = int(input("Enter Employee ID: "))
            delete_employee(emp_id)
            print("Employee deleted successfully!")

        elif choice == '5':
            print("Exiting...")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()

