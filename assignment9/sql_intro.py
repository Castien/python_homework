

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

# try:
#     print("Database connection successful")
# except sqlite3.Error as e:
#     print(f"Error connecting to database: {e}")
# finally:
#     conn.close()


# Task 2: Define Database Structure
# We have publishers that publish magazines.  
# Each publisher has a unique name, and so does each magazine.  
# There is a one-to-many relationship between publishers and magazines.  
# We also have subscribers, and each subscriber has a name and an address.  
# We have a many-to-many association between subscribers and magazines, 
# because a subscriber may subscribe to several magazines, and a magazine may have many subscribers.  
# So, we have a join table called subscriptions.  
# The subscriptions table also stores the expiration_date (a string) for the subscription.  
# All the names, the address, and the expiration_date must be non-null.
# Think for a minute.  There is a one-to-many relationship between publishers and magazines.  
# Which table has a foreign key? Where does the foreign key point?  
# How about the subscriptions table: What foreign keys does it have?
# Add SQL statements to sql_intro.py that create the following tables:
# publishers
# magazines
# subscribers
# subscriptions 
# Be sure to include the columns you need in each, with the right data types, 
# with UNIQUE and NOT NULL constraints as needed, and with foreign keys as needed. 
# You can reuse column names if you choose, i.e. you might have a name column for publishers and a name column for magazines. 
# If you need to start over, you can delete db/magazines.db.
# Open the db/magazines.db file in VSCode to confirm that the tables are created.


try:
    # create table - publishers
    conn.execute("""CREATE TABLE IF NOT EXISTS publishers (publisher_id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL)""")

    # create table - magazines
    conn.execute("""CREATE TABLE IF NOT EXISTS magazines (magazine_id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, publisher_id INTEGER NOT NULL, FOREIGN KEY (publisher_id) REFERENCES publishers(publisher_id))""")

    # create table - subscribers
    conn.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (subscriber_id INTEGER PRIMARY KEY, name TEXT NOT NULL, address TEXT NOT NULL)""")

    # create table - subscriptions
    conn.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (subscription_id INTEGER PRIMARY KEY, magazine_id INTEGER NOT NULL, subscriber_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL, FOREIGN KEY (magazine_id) REFERENCES magazines(magazine_id), FOREIGN KEY (subscriber_id) REFERENCES subscribers(subscriber_id), UNIQUE (magazine_id, subscriber_id))""")

    conn.commit()
    print("Tables created successfully")

except sqlite3.Error as e:
    print(f"Database error: {e}")

finally:
    conn.close()





