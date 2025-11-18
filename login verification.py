import mysql.connector

# Connect to MySQL database
conn = mysql.connector.connect(
    host="localhost",
    user="root",  # replace with your MySQL username
    password="prince",  # replace with your MySQL password
    database="LoginIdPass"  # replace with your database name
)

cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username VARCHAR(255) PRIMARY KEY,
    password VARCHAR(255)
)
""")


def register_user():
    username = input("Enter User ID: ")
    password = input("Enter Password: ")

    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
        conn.commit()
        print("User registered successfully!")
    except mysql.connector.errors.IntegrityError:
        print("Username already exists!")


def verify_user():
    username = input("Enter User ID: ")
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))

    if cursor.fetchone():
        verify_password(username)
    else:
        print(" Invalid User ID")


def verify_password(username):
    password = input("Enter Password: ")
    cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))

    if cursor.fetchone():
        print("\n Password is valid! You're logged in!")
    else:
        print(" Invalid Password")



while True:
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        register_user()
    elif choice == "2":
        verify_user()
    elif choice == "3":
        break
    else:
        print("Invalid choice!")

# Close connection
cursor.close()
conn.close()
