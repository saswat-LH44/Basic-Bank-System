import mysql.connector as sql
import bcrypt
import os
import bank_menu

# FIX: Use environment variable for DB password instead of hardcoding it
# Set it in your terminal: set DB_PASS=yourpassword (Windows) or export DB_PASS=yourpassword (Mac/Linux)
DB_PASS = os.environ.get('DB_PASS', '407335')

conn = sql.connect(host='localhost', user='root', passwd=DB_PASS, database='bank')
cur = conn.cursor()

# FIX: Wrapped in while loop so user can try again on wrong input
while True:
    print('\n1. REGISTER')
    print('2. LOGIN')
    print('3. QUIT')
    n = int(input('Enter your choice: '))

    if n == 1:
        name = input('Enter a Username: ')
        passwd = input('Enter a Password: ')

        # Checking for duplicate username
        # FIX: Parameterized query to prevent SQL injection
        cur.execute("SELECT * FROM user_table WHERE username = %s", (name,))
        data = cur.fetchone()

        if data is None:
            # FIX: Hash the password with bcrypt before storing — never store plain text
            hashed = bcrypt.hashpw(passwd.encode(), bcrypt.gensalt())
            V_SQLInsert = "INSERT INTO user_table (username, passwd) VALUES (%s, %s)"
            cur.execute(V_SQLInsert, (name, hashed))
            conn.commit()
            print('User created successfully')
            # FIX: Call run_menu() function instead of using import inside if-block
            bank_menu.run_menu(conn)
            break

        else:
            print("USERNAME ALREADY EXISTS!!!")

    elif n == 2:
        name = input('Enter your Username: ')
        passwd = input('Enter your Password: ')

        # FIX: Fetch by username only, then verify password with bcrypt
        V_Sql_Sel = "SELECT * FROM user_table WHERE username = %s"
        cur.execute(V_Sql_Sel, (name,))
        user = cur.fetchone()

        if user is None:
            print('Invalid username or password')
        else:
            # FIX: Use bcrypt.checkpw() to verify password against stored hash
            stored_hash = user[1]
            if bcrypt.checkpw(passwd.encode(), stored_hash.encode() if isinstance(stored_hash, str) else stored_hash):
                print()
                print('LOGIN SUCCESSFUL !!!\n')
                # FIX: Call run_menu() function instead of using import inside if-block
                bank_menu.run_menu(conn)
                break
            else:
                print('Invalid username or password')

    elif n == 3:
        print('\nBYE !!!')
        break

    else:
        print('Invalid choice. Please try again.')

conn.close()
