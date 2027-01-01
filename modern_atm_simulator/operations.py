# Import the financial account of the user account and the store accounts
from authentication import accounts

# Create a list to store all made transactions
transactions = []

# Deposit money to the user account
def deposit_money(current_balance, operation_type, amount_money, account_name, operation_state):
    
    # If the amount of money entered to deposit in the user account is minor or equal to zero
    if amount_money <= 0:

        # The amount of money to deposit can't to be zero
        print("La cantidad de dinero ingresada para depositar no debe ser menor o igual a cero")
        return current_balance

    # If the amount of money is major correctly
    else:

        # Add the amount money enter to the current balance of the user account
        current_balance += amount_money

        # Save the deposit money to the transactions
        transactions.append({
            "Tipo de Operacion": operation_type,
            "Cantidad de Dinero Depositado": amount_money,
            "Cuenta de Destino": account_name,
            "Estado de la Operacion": operation_state
        })

        # Indicate that the amount money to deposit was made successfully
        print(f"Se han depositado ${amount_money} al saldo de la cuenta de {account_name}")
        return current_balance

# Withdraw money by the account
def withdraw_money(current_balance, operation_type, amount_money, account_name, operation_state):

    # If the amount money to withdrawn is minor or equal to zero
    if amount_money <= 0:

        # Indicate that the money to withdrawn must not be minor or equal to zero
        print("La cantidad de dinero a retirar no debe ser menor o igual a 0")
        return current_balance

    # If the amount money is major to the current balance
    elif amount_money > current_balance:

        # Indicate that the money to withdrawn is major to the current balance in the account
        print("Saldo insuficiente para realizar el retiro")
        return current_balance

    # If the amount money is correctly
    else:

        # Subtract the amount money to be withdrawn by the user account
        current_balance -= amount_money

        # Save the withdraw money to the transactions
        transactions.append({
            "Tipo de Operacion": operation_type,
            "Cantidad de Dinero Retirado": amount_money,
            "Cuenta de Destino": account_name,
            "Estado de la Operacion": operation_state
        })

        # Indicate that the amount money to withdraw was made successfully
        print(f"Se han retirado ${amount_money} del saldo de la cuenta de {account_name}")
        return current_balance

# Make transfer to the account
def transfer_money(current_balance, operation_type, account_name, amount_money, operation_state):

    # If the amount money to transfer is minor or equal to zero
    if amount_money <= 0:

        # Indicate that the amount money to transfer must not be minor or equal to zero
        print("La cantidad de dinero que quiere transferir no debe ser menor o igual a cero")
        return current_balance

    # If the amount money is minor or equal to zero
    elif amount_money > current_balance:

        # Indicate that the transfer amount money is major to the current balance
        print("El dinero que se quiere transferir es mayor a la cantidad de dinero actual")
        return current_balance

    # If the account name it's not exists in the modern automated teller machine simulator
    elif account_name != accounts.get("Nombre"):
        
        print("La cuenta de destino es incorrecta")
        return current_balance

    # If the amount money to make transfer is correctly
    else:
        
        # Transfer the money to the user account
        current_balance -= amount_money

        # Save the transfer money to the transactions
        transactions.append({
            "Tipo de Operacion": operation_type,
            "Cantidad de Dinero Transferido": amount_money,
            "Cuenta de Destino": account_name,
            "Estado de la Operacion": operation_state
        })

        # Indicate that the amount money to transfer was made successfully
        print(f"Se han transferido ${amount_money} a la cuenta de {account_name}")
        return current_balance

# Query the current balance
def query_current_balance(total_balance):

    # Display the current balance of the user
    return print(f"El saldo actual es ${total_balance}")

# View the all made transactions
def view_transactions_history():

    # Display the transactions history
    for transaction in transactions:
        print("Historial de Transacciones")
        
        for key, value in transaction.items():
            print(f"{key}: {value}")