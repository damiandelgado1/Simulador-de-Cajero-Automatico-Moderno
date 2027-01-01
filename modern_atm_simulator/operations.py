# Import the store accounts
from authentication import accounts

# Create an list to store all made transactions
transactions = []

# Deposit money to the user account
def deposit_money(current_balance, operation_type, amount_money, account_name, operation_state):
    
    # If the amount of money entered to deposit in the user account is minor or equal to zero
    if amount_money <= 0:

        # Indicate that the amount of money to deposit must not be zero
        print("La cantidad de dinero ingresada para depositar no debe ser cero")
        return current_balance

    # If the amount of money is correct
    else:
        
        # Add the entered amount of money to the current balance of the user's account
        current_balance += amount_money

        # Save the deposit money to the lists of transactions
        transactions.append({
            "Tipo de Operacion": operation_type,
            "Cantidad de Dinero Depositado": amount_money,
            "Cuenta de Destino": account_name,
            "Estado de la Operacion": operation_state
        })

        # Indicate that the amount of money to deposit was made successfully
        print(f"Se han depositado ${amount_money} al saldo de la cuenta de {account_name}")
        return current_balance

# Withdraw money by the account
def withdraw_money(current_balance, operation_type, amount_money, account_name, operation_state):

    # If the amount of money to withdrawn is minor or equal to zero
    if amount_money <= 0:

        # Indicate that the money to withdrawn must not be zero
        print("La cantidad de dinero a retirar no debe ser cero")
        return current_balance

    # If the amount of money is major to the current balance
    elif amount_money > current_balance:

        # Indicate that the money to withdrawn is major to the current balance in the account
        print("Saldo insuficiente para realizar el retiro")
        return current_balance

    # If the amount of money is correct
    else:

        # Subtract the amount of money to be withdrawn of the user account
        current_balance -= amount_money

        # Save the withdraw money to the lists of transactions
        transactions.append({
            "Tipo de Operacion": operation_type,
            "Cantidad de Dinero Retirado": amount_money,
            "Cuenta de Destino": account_name,
            "Estado de la Operacion": operation_state
        })

        # Indicate that the amount of money to withdraw was made successfully
        print(f"Se han retirado ${amount_money} del saldo de la cuenta de {account_name}")
        return current_balance

# Make an transfer to the user account
def transfer_money(current_balance, operation_type, account_name, amount_money, operation_state):

    # If the amount of money to transfer is minor or equal to zero
    if amount_money <= 0:

        # Indicate that the amount of money to transfer must not be to zero
        print("La cantidad de dinero que quiere transferir no debe ser cero")
        return current_balance

    # If the amount of money is major to the current balance
    elif amount_money > current_balance:

        # Indicate that the transfer amount of money is major to the current balance
        print("El dinero que se quiere transferir es mayor a la cantidad de dinero actual")
        return current_balance

    # If the account name it's not exists in the modern automated teller machine simulator
    elif account_name != accounts.get("Nombre"):

        # Indicate that the account name is incorrect
        print("La cuenta de destino a la que se quiere transferir el dinero es incorrecta")
        return current_balance

    # If the amount of money to make transfer is correct
    else:
        
        # Transfer the money to the user account
        current_balance -= amount_money

        # Save the transfer money to the lists of transactions
        transactions.append({
            "Tipo de Operacion": operation_type,
            "Cantidad de Dinero Transferido": amount_money,
            "Cuenta de Destino": account_name,
            "Estado de la Operacion": operation_state
        })

        # Indicate that the amount of money to transfer was made successfully
        print(f"Se han transferido ${amount_money} a la cuenta de {account_name}")
        return current_balance

# Query the current balance of the account
def query_current_balance(total_balance):

    # Display the current balance of the user account
    return print(f"El saldo actual es ${total_balance}")

# View the transactions history
def view_transactions_history():

    # Display the history of completed transactions
    for transaction in transactions:
        print("Historial de Transacciones")
        
        # Loop through the each transaction in the lists of transactions and display the transaction details
        for key, value in transaction.items():
            print(f"{key}: {value}")