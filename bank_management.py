import mysql.connector

# Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",      
    password="Donson@1027",      
    database="bankdb"
)
cursor = db.cursor()

def create_account():
    name = input("Enter Account Holder Name: ")
    balance = float(input("Enter Initial Deposit Amount: "))
    cursor.execute("INSERT INTO accounts (name, balance) VALUES (%s, %s)", (name, balance))
    db.commit()
    print("✅ Account created successfully!\n")

def view_accounts():
    cursor.execute("SELECT * FROM accounts")
    for acc in cursor.fetchall():
        print(f"Account No: {acc[0]}, Name: {acc[1]}, Balance: ₹{acc[2]}")
    print()

def deposit_money():
    acc_no = int(input("Enter Account Number: "))
    amount = float(input("Enter Deposit Amount: "))
    cursor.execute("UPDATE accounts SET balance = balance + %s WHERE account_number = %s", (amount, acc_no))
    db.commit()
    print("💰 Amount deposited successfully!\n")

def withdraw_money():
    acc_no = int(input("Enter Account Number: "))
    amount = float(input("Enter Withdrawal Amount: "))
    cursor.execute("SELECT balance FROM accounts WHERE account_number = %s", (acc_no,))
    result = cursor.fetchone()
    if result and result[0] >= amount:
        cursor.execute("UPDATE accounts SET balance = balance - %s WHERE account_number = %s", (amount, acc_no))
        db.commit()
        print("💸 Withdrawal successful!\n")
    else:
        print("❌ Insufficient Balance or Invalid Account!\n")

def check_balance():
    acc_no = int(input("Enter Account Number: "))
    cursor.execute("SELECT name, balance FROM accounts WHERE account_number = %s", (acc_no,))
    result = cursor.fetchone()
    if result:
        print(f"Account Holder: {result[0]}, Current Balance: ₹{result[1]}\n")
    else:
        print("❌ Account not found!\n")

def delete_account():
    acc_no = int(input("Enter Account Number to Delete: "))
    cursor.execute("DELETE FROM accounts WHERE account_number = %s", (acc_no,))
    db.commit()
    print("🗑️ Account deleted successfully!\n")

# Main Menu
while True:
    print("===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create New Account")
    print("2. View All Accounts")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Check Balance")
    print("6. Delete Account")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == '1':
        create_account()
    elif choice == '2':
        view_accounts()
    elif choice == '3':
        deposit_money()
    elif choice == '4':
        withdraw_money()
    elif choice == '5':
        check_balance()
    elif choice == '6':
        delete_account()
    elif choice == '7':
        print("👋 Thank you for using Bank Management System!")
        break
    else:
        print("❌ Invalid choice! Please try again.\n")
