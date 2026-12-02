

# Task 1: Create a New SQLite Database
# Within your python_homework repository, create an assignment9 git branch.
# Make the assignment9 folder the working folder.
# Within the assignment9 folder, create a file sql_intro.py.
# Write code to connect to a new SQLite database, ../db/magazines.db and to close the connection.
# Execute the script and confirm the database file is created. 
# Note: All SQL statements should be executed within a try block, followed by a corresponding except block, 
# because any SQL statement can cause an exception to be raised.


import sqlite3

conn = sqlite3.connect("../db/magazines.db")

try:
    print("Database connection successful")
except sqlite3.Error as e:
    print(f"Error connecting to database: {e}")
finally:
    conn.close()
