import mysql.connector
class DBManager:
    def connect(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            port="3306",
            user="root",
            password="sawliha@21",
            database="user_management"
        )
        self.cursor = self.conn.cursor(dictionary=True)

    def register(self, name, username, password, address):
        self.cursor.execute(
            "INSERT INTO users (name, username, password, address) VALUES (%s,%s,%s,%s)",
            (name, username, password, address)
        )
        self.conn.commit()

    def login(self, username, password):
        self.cursor.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, password)
        )
        return self.cursor.fetchone()

    def change_password(self, id, password):
        self.cursor.execute(
            "UPDATE users SET password=%s WHERE id=%s",
            (password, id)
        )
        self.conn.commit()

    def change_address(self, id, address):
        self.cursor.execute(
            "UPDATE users SET address=%s WHERE id=%s",
            (address, id)
        )
        self.conn.commit()

    def delete_user(self, id):
        self.cursor.execute("DELETE FROM users WHERE id=%s", (id,))
        self.conn.commit()

    def close(self):
        self.cursor.close()
        self.conn.close()
