import time

# Initializing a simple database
atm_database = {}

# *************** DECORATORS *************************
# Logs the funciton nanme
def log_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Performing operation: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

# Check user authorization
def authorization_decorator(func):
    def wrapper(user, *args, **kwargs):
        if user != "admin":
            print("You do not have access.")
            return
        return func(user, *args, **kwargs)
    return wrapper

# Measure execution time
def timing_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Execution time:  {end_time-start_time} seconds.")
        return result
    return wrapper

# Chekcs if amount is number and greater than 0
def validation_decorator(func):
    def wrapper (user, account_number, amount):
        if not isinstance(amount, (int, float)):
            print("Invalid, must be a number.")
            return
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
        return func(user, account_number, amount)
    return wrapper

# ************** ATM FUNCTIONS ***********************

@log_decorator
@authorization_decorator
def check_balance(user, account_number):
    return atm_database.get(account_number, "Account not found.")

@log_decorator
@authorization_decorator
@timing_decorator
@validation_decorator
def deposit(user, account_number, amount):
    if account_number in atm_database:
        atm_database[account_number] += amount
        print(f"Successfully deposited ${amount}. Current balance: ${atm_database[account_number]}")
    else:
        print("Account not found.")

@log_decorator
@authorization_decorator
@timing_decorator
@validation_decorator
def withdraw(user, account_number, amount):
    if account_number in atm_database:
        if atm_database[account_number] >= amount:
            atm_database[account_number] -= amount
            print(f"Successfully withdrew ${amount}. Current balance: ${atm_database[account_number]}")
        else:
            print("Insufficient balance.")
    else:
        print("Account not found.")

@log_decorator
@authorization_decorator
@timing_decorator
def delete_account(user, account_number):
    if account_number in atm_database:
        del atm_database[account_number]
        print(f"Account '{account_number}' deleted successfully.")
    else:
        print(f"'{account_number}' not found in the database.")

atm_database = {"123456": 1000, "654321": 500}  # Sample accounts

# Test for checking balance of valid account
# Expected output: logs + returns 1000
print(check_balance("admin", "123456"))

# Test for valid deposit
# Expected output: logs + deposit success + updated balance 1200 + time
deposit("admin", "123456", 200)

# Test for invalid deposit (non-numeric amount)
# Expected output: logs + "Invalid, Must be a number."
deposit("admin", "123456", "two hundred")

# Test for valid withdrawal
# Expected output: logs + withdraw success + updated balance + time
withdraw("admin", "123456", 300)

# Test for withdrawal with insufficient funds
# Expected output: logs + "Insufficient balance."
withdraw("admin", "123456", 2000)

# Test for checking updated balance
# Expected output: logs + returns updated balance
print(check_balance("admin", "123456"))

# Test for deleting an account
# Expected output: logs + delete success + time
delete_account("admin", "654321")

# Test for checking deleted account
# Expected output: logs + "Account not found."
print(check_balance("admin", "654321"))

# Test for unauthorized user trying to deposit
# Expected output: logs + "Unauthorized access."
deposit("user", "123456", 100)
