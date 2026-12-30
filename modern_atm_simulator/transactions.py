# Data of the Transactions
class Transaction:
    def __init__(self, operation_type, deposited_amount, destination_account, operation_state):
        self.operation_type = operation_type
        self.deposited_amount = deposited_amount
        self.destination_account = destination_account
        self.operation_state = operation_state