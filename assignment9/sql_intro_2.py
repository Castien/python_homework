

# Task 5: Read Data into a DataFrame
# You will now use Pandas to create summary data from the ../db/lesson.db database you populated as part of the lesson.  
# We want to find out how many times each product has been ordered, and what was the total price paid by product.
# While still within the python_homework/assignment9 directory, create a program, sql_intro_2.py.
# Read data into a DataFrame. The SQL statement should retrieve the line_item_id, quantity, product_id, product_name, 
# and price from a JOIN of the line_items table and the products table. 
# Hint: Your ON statement would be ON line_items.product_id = products.product_id.
# Print the first 5 lines of the resulting DataFrame. Run the program to make sure this much works.
# Add a column to the DataFrame called "total". 
# This is the quantity times the price. (df['total'] = df['quantity'] * df['price'].) 
# Print out the first 5 lines of the DataFrame to make sure this works.
# Add groupby() code to group by the product_id. 
# Use an agg() method that specifies 'count' for the line_item_id column, 'sum' for the total column, and 'first' for the 'product_name'. 
# Print out the first 5 lines of the resulting DataFrame. Run the program to see if it is correct so far.
# Sort the DataFrame by the product_name column.
# Add code to write this DataFrame to a file order_summary.csv, which should be written in the assignment9 directory. 
# Verify that this file is correct.


import sqlite3
import pandas as pd

conn = sqlite3.connect("../db/lesson.db")

try:
    # retrieve order information
    query = """SELECT line_items.line_item_id, line_items.quantity, products.product_id, products.product_name, products.price FROM line_items JOIN products ON line_items.product_id = products.product_id"""

    df = pd.read_sql_query(query, conn)

    print("Original DataFrame:")
    print(df.head())

    # calculating total price
    df['total'] = df['quantity'] * df['price']

    print("\nDataFrame with Total:")
    print(df.head())

    # group by product ID
    summary = df.groupby('product_id').agg({ 'line_item_id': 'count', 'total': 'sum', 'product_name': 'first'})

    print("\nGrouped DataFrame:")
    print(summary.head())

    # sort by product name
    summary = summary.sort_values('product_name')

    print("\nSorted DataFrame:")
    print(summary.head())

    # export to CSV
    summary.to_csv("order_summary.csv")

    print("\nCSV file created successfully")

except sqlite3.Error as e:
    print(f"Database error: {e}")

finally:
    conn.close()

    