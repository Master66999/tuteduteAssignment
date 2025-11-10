def main_menu():
    """Displays the main menu and returns user's choice"""
    print("\n--- Employee Management System ---")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search for Employee")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    return choice


def add_employee(employees):
    """Adds a new employee to the dictionary"""
    try:
        emp_id = int(input("Enter Employee ID: "))
        
        # Check if ID already exists
        if emp_id in employees:
            print("Employee ID already exists. Please enter a unique ID.")
            return
        
        name = input("Enter Employee Name: ")
        age = int(input("Enter Employee Age: "))
        department = input("Enter Employee Department: ")
        salary = float(input("Enter Employee Salary: "))
        
        # Add employee to dictionary
        employees[emp_id] = {
            'name': name,
            'age': age,
            'department': department,
            'salary': salary
        }
        
        print("Employee successfully added!")
    except ValueError:
        print("Invalid input. Please enter valid data types.")


def view_employees(employees):
    """Displays all employee details"""
    if not employees:
        print("No employees available.")
        return
    
    # Display in table format
    print("\n--- Employee Details ---")
    print(f"{'ID':<10} {'Name':<20} {'Age':<10} {'Department':<15} {'Salary':<10}")
    print("-" * 70)
    
    for emp_id, details in employees.items():
        print(f"{emp_id:<10} {details['name']:<20} {details['age']:<10} {details['department']:<15} {details['salary']:<10}")


def search_employee(employees):
    """Searches for an employee by ID"""
    try:
        emp_id = int(input("Enter Employee ID to search: "))
        
        if emp_id in employees:
            details = employees[emp_id]
            print("\n--- Employee Found ---")
            print(f"ID: {emp_id}")
            print(f"Name: {details['name']}")
            print(f"Age: {details['age']}")
            print(f"Department: {details['department']}")
            print(f"Salary: {details['salary']}")
        else:
            print("Employee not found.")
    except ValueError:
        print("Invalid ID format. Please enter a valid integer ID.")


def main():
    # Initialize dictionary with sample data
    employees = {
        101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000}
    }
    
    while True:
        choice = main_menu()
        
        if choice == '1':
            add_employee(employees)
        elif choice == '2':
            view_employees(employees)
        elif choice == '3':
            search_employee(employees)
        elif choice == '4':
            print("Thank you for using the Employee Management System!")
            break
        else:
            print("Invalid choice. Please enter a number between 1-4.")


if __name__ == "__main__":
    main()