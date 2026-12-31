# Import the financial account of the user account and the store accounts
from account import Financial_Account
from authentication import accounts

# Call the financial account object
current_balance_account = Financial_Account()

# Create a dictionary to store the all transactions
transactions = {}

# Deposit money to the user account
def deposit_money(amount_money):

    # If the amount of money entered to deposit in the user account is minor or equal to zero
    if amount_money <= 0:

        # The amount of money to deposit can't to be zero
        print("La cantidad de dinero ingresada para depositar debe ser mayor a cero")

    # If the amount of money is major to zero
    else:

        # Add the amount money enter to the current balance of the financial account by the user account
        current_balance_account.current_balance += amount_money

        # Indicate that the amount money to deposit was made successfully
        print(f"Se han depositado ${amount_money} al saldo de la cuenta del usuario")
        print(f"El Saldo Actual de la Cuenta del Usuario es: ${current_balance_account.current_balance}")

# Withdraw money by the account
def withdraw_money(amount_money):

    # If the amount money to withdrawn is major to the current amount money
    if amount_money > current_balance_account.current_balance:

        # Indicate that the amount money to withdrawn is major to the current amount money of the account
        print("La cantidad de dinero a retirar es mayor a la cantidad de dinero actual de la cuenta")

    # If the amount money to withdrawn is minor or equal to zero
    elif amount_money <= 0:

        # Indicate that the money to withdrawn must not be minor or equal to zero
        print("La cantidad de dinero a retirar no debe ser menor o igual a 0")

    # If the amount money is correctly
    else:

        # Subtract the amount money to be withdrawn by the user account
        current_balance_account.current_balance -= amount_money

        # Indicate that the amount money was made successfully
        print(f"Se han retirado ${amount_money} del saldo de la cuenta del usuario")

# Make transfer to the account
def transfer_money(name, amount_money):

    # Loop through each account in the accounts store
    for account in accounts.values():

        # If the name account to which you want to transfer money is incorrectly
        if name != account["Nombre"]:

            # Indicate that the name of account is incorrectly
            print("El Nombre de la Cuenta a la que se quiere hacer la transferencia es incorrecta")

        # If the amount money is minor or equal to zero
        elif amount_money <= 0:

            # Indicate that the transfer amount money must not be minor or equal to zero
            print("El dinero que se quiere transferir no debe ser menor o igual a cero")

        # If the amount money is major to 0 and the user account to make transfer is correctly
        else:

            # Transfer the money to the user account
            current_balance_account.current_balance += amount_money
            
            # Indicate that the transfer make successfully
            print(f"La transferencia se realizo correctamente")

# Query the current balance
def query_current_balance():

    # Display the current balance of the user
    print(f"El saldo actual es {current_balance_account.current_balance}")