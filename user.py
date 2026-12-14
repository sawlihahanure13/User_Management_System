class User:
    def __init__(self, name, username, password, address):
        self.name = name
        self.username = username
        self.password = password
        self.address = address
    def details(self):
        print("Name:", self.name)
        print("Username:", self.username)
        print("Address:", self.address)

    def change_password(self, password):
        self.password = password

    def change_address(self, address):
        self.address = address
