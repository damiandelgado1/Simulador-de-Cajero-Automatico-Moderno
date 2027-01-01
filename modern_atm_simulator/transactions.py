# Data of the Transactions
class Transaction:
    def __init__(self, operation_type, amount_money, account_name, operation_state):
        self.operation_type = operation_type
        self.amount_money = amount_money
        self.account_name = account_name
        self.operation_state = operation_state