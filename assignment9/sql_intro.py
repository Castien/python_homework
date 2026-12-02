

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


# Task 3: Populate Tables with Data
# Add the following line to sql_intro.py, right after the statement that connects to the database. 
# Use exactly as written (later tasks depend on this):
# conn.execute("PRAGMA foreign_keys = 1")
# This line tells SQLite to make sure the foreign keys are valid.
# Create functions, one for each of the tables, to add entries. 
# Include code to handle exceptions as needed, and to ensure that there is no duplication of information. 
# The subscribers name and address columns don't have unique values
# -- you might have several subscribers with the same name. 
# But when creating a subscriber, check that you don't already have an entry where both the name 
# and the address are the same as for the one you are trying to create.
# Add code to the main line of your program to populate each of the 4 tables with at least 3 entries. 
# Don't forget the commit!
# Run the program several times. 
# View the database to ensure that you are creating the right information, without duplication.

# Task 4: Write SQL Queries
# Write a query to retrieve all information from the subscribers table.
# Write a query to retrieve all magazines sorted by name.
# Write a query to find magazines for a particular publisher, one of the publishers you created. 
# This requires a JOIN.
# Add these queries to your script. For each, print out all the rows returned by the query.


conn.execute("PRAGMA foreign_keys = 1")


# publisher function
def add_publisher(conn, name):
    try:
        result = conn.execute("SELECT * FROM publishers WHERE name = ?", (name,)).fetchone()
        
        if result is None:
            conn.execute("INSERT INTO publishers (name) VALUES (?)", (name,))

    except sqlite3.Error as e:
        print(f"Publisher error: {e}")

# magazine function
def add_magazine(conn, name, publisher_name):
    try:
        result = conn.execute("SELECT * FROM magazines WHERE name = ?", (name,)).fetchone()

        publisher = conn.execute("SELECT publisher_id FROM publishers WHERE name = ?", (publisher_name,)).fetchone()

        if result is None and publisher is not None:
            conn.execute("""INSERT INTO magazines (name, publisher_id) VALUES (?, ?)""", (name, publisher[0]))

    except sqlite3.Error as e:
        print(f"Magazine error: {e}")

# subscriber function
def add_subscriber(conn, name, address):
    try:
        result = conn.execute("""SELECT * FROM subscribers WHERE name = ? AND address = ?""", (name, address)).fetchone()

        if result is None:
            conn.execute("""INSERT INTO subscribers (name, address) VALUES (?, ?)""", (name, address))

    except sqlite3.Error as e:
        print(f"Subscriber error: {e}")

# subscription function
def add_subscription(conn, magazine_name, subscriber_name,
                     expiration_date):
    try:
        magazine = conn.execute(
            "SELECT magazine_id FROM magazines WHERE name = ?", (magazine_name,)).fetchone()

        subscriber = conn.execute("""SELECT subscriber_id FROM subscribers WHERE name = ?""", (subscriber_name,)).fetchone()

        if magazine is None or subscriber is None:
            return

        result = conn.execute("""SELECT * FROM subscriptions WHERE magazine_id = ? AND subscriber_id = ?""", (magazine[0], subscriber[0])).fetchone()

        if result is None:
            conn.execute(
                """INSERT INTO subscriptions (magazine_id, subscriber_id, expiration_date) VALUES (?, ?, ?)""", (magazine[0], subscriber[0], expiration_date))

    except sqlite3.Error as e:
        print(f"Subscription error: {e}")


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

    # Add publishers
    add_publisher(conn, "Marvel Comics")
    add_publisher(conn, "DC Comics")
    add_publisher(conn, "Dark Horse")

    # Add magazines
    add_magazine(conn, "Spider-Man", "Marvel Comics")
    add_magazine(conn, "X-Men", "Marvel Comics")
    add_magazine(conn, "Green Lantern", "DC Comics")
    add_magazine(conn, "Fables", "Dark Horse")

    # Add subscribers
    add_subscriber(conn, "Tony Stark", "123 Nerd St")
    add_subscriber(conn, "Thor Odinson", "456 Rainbow Road")
    add_subscriber(conn, "Wade Wilson", "789 Fourth Wall Ave")
    add_subscriber(conn, "Peter Quill", "1011 Star Lord Court")
	
    # Add subscriptions
    add_subscription(conn, "Spider-Man", "Tony Stark", "2027-12-01")
    add_subscription(conn, "Fables", "Thor Odinson", "2027-06-01")
    add_subscription(conn, "X-Men", "Wade Wilson", "2027-09-01")
    add_subscription(conn, "Green Lantern", "Wade Wilson", "2027-09-01")
    add_subscription(conn, "X-Men", "Peter Quill", "2027-09-01")


    conn.commit()
    print("Tables created successfully")

    # retrieve all subscribers
    print("\nAll Subscribers:")
    results = conn.execute("SELECT * FROM subscribers")
    for row in results:
        print(row)

    # retrieve all magazines sorted
    print("\nAll Magazines:")
    results = conn.execute("SELECT * FROM magazines ORDER BY name")
    for row in results:
        print(row)

    # find magazine by publisher
    print("\nMagazines Published by Marvel Comics:")
    results = conn.execute("""SELECT magazines.name, publishers.name FROM magazines JOIN publishers ON magazines.publisher_id = publishers.publisher_id WHERE publishers.name = 'Marvel Comics'""")
    for row in results:
        print(row)

except sqlite3.Error as e:
    print(f"Database error: {e}")

finally:
    conn.close()










