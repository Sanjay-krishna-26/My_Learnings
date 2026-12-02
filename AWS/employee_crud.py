
import mysql.connector

# Connect to AWS RDS MySQL
conn = mysql.connector.connect(
    host="streamline-db-instance.cbyywu4i4h2z.ap-south-2.rds.amazonaws.com",
    user="admin",
    password="Password",
    database="demoDB",
    port=3306
)

cursor = conn.cursor()

print("Connected to AWS RDS MySQL successfully!")

while True:
    print("\n===== EMPLOYEE CRUD OPERATIONS =====")
    print("1. Insert Employee")
    print("2. Display Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # INSERT
    if choice == '1':
        name = input("Enter name: ")
        email = input("Enter email: ")
        position = input("Enter position: ")
        salary = float(input("Enter salary: "))

        sql = """
        INSERT INTO employee (name, email, position, salary)
        VALUES (%s, %s, %s, %s)
        """
        values = (name, email, position, salary)

        cursor.execute(sql, values)
        conn.commit()

        print("Employee inserted successfully!")

    # SELECT
    elif choice == '2':
        cursor.execute("SELECT * FROM employee")
        records = cursor.fetchall()

        print("\nEmployee Records:")
        for row in records:
            print(row)

    # UPDATE
    elif choice == '3':
        emp_id = int(input("Enter employee ID to update: "))
        salary = float(input("Enter new salary: "))

        sql = "UPDATE employee SET salary = %s WHERE id = %s"
        cursor.execute(sql, (salary, emp_id))
        conn.commit()

        print("Employee updated successfully!")

    # DELETE
    elif choice == '4':
        emp_id = int(input("Enter employee ID to delete: "))

        sql = "DELETE FROM employee WHERE id = %s"
        cursor.execute(sql, (emp_id,))
        conn.commit()

        print("Employee deleted successfully!")

    # EXIT
    elif choice == '5':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")

cursor.close()
conn.close()

print("Database connection closed.")
