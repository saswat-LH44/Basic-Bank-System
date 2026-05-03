import mysql.connector as sql


# FIX: Wrapped everything in run_menu() so main.py can call it properly
#      instead of using "import bank_menu" inside an if-block
def run_menu(conn):
    cur = conn.cursor()

    # FIX: Wrapped in while loop so the menu keeps showing after each action
    while True:
        print('\n1.CREATE BANK ACCOUNT')
        print('2.TRANSACTION')
        print('3.CUSTOMER DETAILS')
        print('4.TRANSACTION DETAILS')
        print('5.DELETE DETAILS')
        print('6.QUIT')
        n = int(input('Enter your CHOICE = '))

        if n == 1:  # creating a bank account
            acc_no = int(input('Enter your ACCOUNT NUMBER = '))
            acc_name = input('Enter your ACCOUNT NAME = ')
            ph_no = int(input('Enter your PHONE NUMBER = '))
            add = input('Enter your place = ')
            cr_amt = float(input('Enter your credit amount = '))

            # FIX: Parameterized query to prevent SQL injection
            V_SQLInsert = "INSERT INTO customer_details VALUES(%s, %s, %s, %s, %s)"
            cur.execute(V_SQLInsert, (acc_no, acc_name, ph_no, add, cr_amt))
            conn.commit()
            print('Account Created Successfully!!!!!')

        elif n == 2:  # processing a transaction
            act_no = int(input('Enter Your Account Number = '))
            # FIX: Parameterized query
            cur.execute("SELECT * FROM customer_details WHERE acct_no = %s", (act_no,))
            data = cur.fetchall()
            count = cur.rowcount

            if count == 0:
                print('Account Number Invalid. Sorry, Try Again Later')
            else:
                print('1.WITHDRAW AMOUNT')
                print('2.ADD AMOUNT')
                ch = int(input('Enter your CHOICE = '))

                if ch == 1:  # amount withdrawal
                    amt_w = float(input('Enter withdrawal amount = '))

                    # FIX: Check balance before allowing withdrawal
                    cur.execute("SELECT cr_amt FROM customer_details WHERE acct_no = %s", (act_no,))
                    balance = cur.fetchone()[0]
                    if amt_w > balance:
                        print(f'Insufficient balance! Available balance = {balance}')
                    else:
                        # FIX: Parameterized queries
                        cur.execute("UPDATE customer_details SET cr_amt = cr_amt - %s WHERE acct_no = %s", (amt_w, act_no))
                        cur.execute("INSERT INTO transactions(acct_no, date, ammt_drwn) VALUES(%s, NOW(), %s)", (act_no, amt_w))
                        conn.commit()
                        print('Account Updated Successfully!!!!!')

                elif ch == 2:  # amount addition
                    amt_a = float(input('Enter amount to be added = '))
                    # FIX: Parameterized queries
                    cur.execute("UPDATE customer_details SET cr_amt = cr_amt + %s WHERE acct_no = %s", (amt_a, act_no))
                    cur.execute("INSERT INTO transactions(acct_no, date, ammt_add) VALUES(%s, NOW(), %s)", (act_no, amt_a))
                    conn.commit()
                    print('Account Updated Successfully!!!!!')

        elif n == 3:  # showing customer details
            act_no = int(input('Enter your account number = '))
            # FIX: Parameterized query
            cur.execute("SELECT * FROM customer_details WHERE acct_no = %s", (act_no,))
            data = cur.fetchone()
            if data is None:
                print('Invalid Account number')
            else:
                # FIX: Use the data already fetched above — the original code ran a
                #      broken second query "WHERE acct_no" with no condition and no value
                print('ACCOUNT NO   =', data[0])
                print('ACCOUNT NAME =', data[1])
                print('PHONE NUMBER =', data[2])
                print('ADDRESS      =', data[3])
                print('BALANCE      =', data[4])

        elif n == 4:  # showing transaction details
            act_no = int(input('Enter your account number = '))
            # FIX: Parameterized query
            cur.execute("SELECT * FROM customer_details WHERE acct_no = %s", (act_no,))
            if cur.fetchone() is None:
                print('Invalid Account number')
            else:
                # FIX: Parameterized query
                cur.execute("SELECT * FROM transactions WHERE acct_no = %s", (act_no,))
                data = cur.fetchall()
                if not data:
                    print('No transactions found for this account.')
                for row in data:
                    print()
                    print('ACCOUNT NO        =', act_no)
                    print('DATE              =', row[1])
                    print('WITHDRAWAL AMOUNT =', row[2])
                    print('AMOUNT ADDED      =', row[3])

        elif n == 5:  # deleting account details
            act_no = int(input("Enter your account number - "))
            print("\nDo you want to delete your account?")
            ch = input("Enter 'y'/'n' - ")
            if ch == 'y':
                # FIX: Parameterized query
                cur.execute("DELETE FROM customer_details WHERE acct_no = %s", (act_no,))
                conn.commit()
                print('ACCOUNT DELETED SUCCESSFULLY')

        elif n == 6:  # exiting
            print("\nBYE !!!")
            break  # FIX: break out of while loop instead of quit()

        else:
            print('Invalid choice. Please try again.')
