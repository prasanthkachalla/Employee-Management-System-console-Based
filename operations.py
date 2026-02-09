from database import connect_db

def add_employee(name, age, department, salary):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO employees (name, age, department, salary) VALUES (?, ?, ?, ?)",
        (name, age, department, salary)
    )

    conn.commit()
    conn.close()

def view_employees():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()

    conn.close()
    return rows

def update_employee(emp_id, salary):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE employees SET salary=? WHERE id=?",
        (salary, emp_id)
    )

    conn.commit()
    conn.close()

def delete_employee(emp_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM employees WHERE id=?", (emp_id,))

    conn.commit()
    conn.close()

