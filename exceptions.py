try:
    name = input("Enter name: ")
    username = input("Enter username: ")
    password = input("Enter password: ")
    address = input("Enter address: ")

    print("\nRegistration successful!")
    print("Name:", name)
    print("Username:", username)
    print("Address:", address)

except Exception as e:
    print("Error:", e)

finally:
    print("Thank You Visit Again")
