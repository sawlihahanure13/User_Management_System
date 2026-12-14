from db_manager import DBManager

db = DBManager()

try:
    db.connect()
    print("Database connected successfully!")

    while True:
        print("\n===== USER MANAGEMENT APP =====")
        print("1. Login")
        print("2. Register")
        print("3. Logout")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            user = db.login(username, password)

            if user is not None:
                print("\nLogin successful!")
                print("Welcome", user["name"])
                print("ID:", user["id"])
                print("Address:", user["address"])
            else:
                print("Invalid username or password!")

        elif choice == "2":
            name = input("Enter name: ")
            username = input("Enter username: ")
            password = input("Enter password: ")
            address = input("Enter address: ")
            db.register(name, username, password, address)
            print("Registration successful!")

        elif choice == "3":
            print("Please login to continue.")

        elif choice == "4":
            print("Thank you for using the application!")
            break

        else:
            print("Invalid choice!")

except Exception as e:
    print("Error:", e)

finally:
    db.close()
