# Data of the account

class Account:
    def __init__(self, first_name, last_name, email, rut, pin):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.rut = rut
        self.pin = pin

# Data of the financial account

class Financial_Account:
    def __init__(self, current_balance, transaction_history, personal_data):
        self.current_balance = current_balance
        self.transaction_history = transaction_history
        self.personal_data = personal_data