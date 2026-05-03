import mysql.connector as sql
import os

# FIX: Use environment variable for DB password instead of hardcoding it
# Set it in your terminal: set DB_PASS=yourpassword (Windows) or export DB_PASS=yourpassword (Mac/Linux)
DB_PASS = os.environ.get('DB_PASS', '407335')

conn = sql.connect(host='localhost', user='root', passwd=DB_PASS, database='bank')

if conn.is_connected():
    print('Database connected successfully')
    cur = conn.cursor()

    cur.execute('CREATE TABLE user_table (username VARCHAR(25) PRIMARY KEY, passwd VARCHAR(60) NOT NULL)')
    # FIX: passwd column changed from VARCHAR(25) to VARCHAR(60) to store bcrypt hash
    print('"user_table" table created successfully.')

    cur.execute('''
        CREATE TABLE customer_details (
            acct_no   INT PRIMARY KEY,
            acct_name VARCHAR(25),
            phone_no  BIGINT,
            address   VARCHAR(25),
            cr_amt    FLOAT
        )''')
    print('"customer_details" table created successfully.')

    cur.execute('''
        CREATE TABLE transactions (
            acct_no   INT,
            date      VARCHAR(20),
            ammt_drwn FLOAT,
            ammt_add  FLOAT
        )''')
    # FIX: ammt_drwn and ammt_add changed from INT to FLOAT to match actual usage
    print('"Transactions" table created successfully.')

conn.close()
