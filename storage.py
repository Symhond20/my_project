import mysql.connector

class SystemDB:
    def __init__(self, my_db= "restodb"):
        self.connection = None
        self.cursor = None
        
        try:
            self.connection = mysql.connector.connect(
                host = "127.0.0.1",
                user = "root",
                database = my_db
            )
            
            if self.connection.is_connected():
                print("Successfully connected to MySQL database")
                self.cursor = self.connection.cursor()
                self.createTables()
        except:
            print("Database error.")
    
    def createTables(self):
        try:
            self.cursor.execute('''CREATE TABLE IF NOT EXISTS restaurant_table(
                                    table_id INT PRIMARY KEY AUTO_INCREMENT,
                                    table_number VARCHAR(10) NOT NULL,
                                    capacity INT NOT NULL,
                                    table_status VARCHAR(20) DEFAULT 'available'
                                )''')
            
            self.cursor.execute('''CREATE TABLE IF NOT EXISTS reservations(
                                    reservation_id INT PRIMARY KEY AUTO_INCREMENT,
                                    guest_name VARCHAR(150) NOT NULL,
                                    contact_number VARCHAR(50) NOT NULL,
                                    selected_date DATE NOT NULL,
                                    selected_time TIME NOT NULL,
                                    guest_count INT NOT NULL,
                                    instructions TEXT,
                                    table_id INT NOT NULL,
                                    FOREIGN KEY (table_id) REFERENCES restaurant_table(table_id)
                                )''')
            
            self.connection.commit()
            print("Table is successfully created.")
        except:
            print("Table error: Table cannot be created.")

    def closeDB(self):
        try:
            if self.cursor is not None:
                self.cursor.close()

            if self.connection is not None and self.connection.is_connected():
                self.connection.close()
                print("MySQL connection closed.")
        except:
            print("Database Error: Can't close the connection.")

SystemDB()