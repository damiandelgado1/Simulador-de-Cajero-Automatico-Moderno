# Import the authentication method to client can register and login in the modern automated teller machine
# Import the operations to deposit money, withdraw money, transfer money, query current balance and view the transactions history
from account import Account, Financial_Account
from transactions import Transaction
from authentication import register_account, login_account
from operations import deposit_money, withdraw_money, transfer_money, query_current_balance, view_transactions_history

# Define the initial balance and user state
balance = 0
user = None

# Create a options menu to made an operation in the modern automated teller machine
def options_menu(option):

    # Define the global state of the balance and user variables
    global balance, user

    # If the option menu selected is register
    if option == 1:

        # Enter the user data
        first_name = input("Ingrese su Nombre: ")
        last_name = input("Ingrese su Apellido: ")
        email = input("Ingrese su Email: ")
        rut = int(input("Ingrese su RUT (Maximo 9 digitos): "))
        pin = int(input("Ingrese su PIN (Maximo 6 digitos): "))

        # Call the function to enter the user data to register an account
        register_user = register_account(first_name, last_name, email, rut, pin)

        # If the user is not exists in the modern automated teller machine simulator
        if register_user is not None:

            # Create an Account
            user = Account(first_name=first_name, last_name=last_name, email=email, rut=rut, pin=pin)

            # Indicate that the a user registered correctly
            print(f"Nuevo usuario registrado: \n"
                f"{user.first_name}\n"
                f"{user.last_name}\n"
                f"{user.email}\n"
                f"{user.rut}\n")

    # If the option menu selected is login
    elif option == 2:

        # Enter the user data to login account
        email = input("Ingrese el Email: ")
        pin = int(input("Ingrese el PIN: "))

        # Call the function to enter the user data to login an account
        login_user = login_account(email, pin)

        # If the user is exists
        if login_user is not None:

            # Indicate that the user login correctly
            print(f"El usuario {login_user} ha iniciado sesion")

    # If the option menu selected is deposit money
    elif option == 3:

        # Enter the deposit information to make a deposit
        operation_type = "Deposito"
        amount_money = int(input("Ingrese la cantidad de Dinero que va a depositar en la Cuenta: "))
        account_name = input("Indique el Nombre de la Cuenta a la que va a depositar el dinero: ")
        operation_state = "Completado"

        # Call the function to deposit money in the user account
        balance = deposit_money(balance, operation_type, amount_money, account_name, operation_state)

        # Save the deposit money information to the transactions object
        money_deposited = Transaction(operation_type=operation_type, amount_money=amount_money, account_name=account_name, operation_state=operation_state)

        # Save the deposit money to the financial account object
        transaction_history = Financial_Account(current_balance=balance, transaction_history=money_deposited, personal_data=user)

        # Display the deposit data
        print("Datos del Deposito")
        print(f"{balance}")

    # If the option menu selected is withdraw money
    elif option == 4:

        # Enter the withdraw information to make a withdraw
        operation_type = "Retiro"
        amount_money = int(input("Ingrese la cantidad de Dinero que va a retirar en la Cuenta: "))
        account_name = input("Indique el Nombre de la Cuenta a la que va a retirar el dinero: ")
        operation_state = "Completado"

        # Call the function to withdraw money in the user account
        balance = withdraw_money(balance, operation_type, amount_money, account_name, operation_state)

        # Save the withdraw money information to the transactions object
        money_withdrawn = Transaction(operation_type=operation_type, amount_money=amount_money, account_name=account_name, operation_state=operation_state)

        # Save the withdraw money to the financial account object
        history_transaction = Financial_Account(current_balance=balance, transaction_history=money_withdrawn, personal_data=user)

        # Display the withdraw data
        print("Datos del Retiro")
        print(f"{balance}")

    # If the option menu selected is transfer money
    elif option == 5:

        # Enter the transfer information to make a transfer
        operation_type = "Transferencia"
        account_name = input("Indique el Nombre de la Cuenta a la que a realizar la transferencia: ")
        amount_money = int(input(f"Ingrese la cantidad de Dinero que va a transferir {account_name}: "))
        operation_state = "Completado"

        # Call the function to transfer money in the user account
        balance = transfer_money(balance, operation_type, account_name, amount_money, operation_state)

        # Save the transfer money information to the transactions object
        money_transferred = Transaction(operation_type=operation_type, amount_money=amount_money, account_name=account_name, operation_state=operation_state)

        # Save the transfer money to the financial account object
        transaction_history = Financial_Account(current_balance=balance, transaction_history=money_transferred, personal_data=user)

        # Display the transfer data
        print("Datos de la Transferencia")
        print(f"{balance}")
        
    # If the option menu selected is query the current balance
    elif option == 6:

        # Call the function to display the current balance in the account
        query_current_balance(balance)

    # If the option menu selected is view the transactions history
    elif option == 7:

        # Call the function to display the transactions history
        view_transactions_history()

    # If the option menu selected is exit of the modern automated teller machine
    elif option == 8:

        # Indicate that the logout session correctly
        print("La sesion se cerro correctamente")

    # If the option menu selected is incorrect
    else:

        # Indicate that the select operation is invalid
        print("Operacion invalida")

# Call the function to execute the modern automatic teller machine simulator
if __name__ == "__main__":

    # Initialize the option menu variable
    option = 0

    # Display the options menu of the modern automated teller machine simulator
    while option != 8:
        print("CAJERO AUTOMATICO MODERNO")
        print("1. Registrarse")
        print("2. Iniciar Sesion")
        print("3. Depositar Dinero")
        print("4. Retirar Dinero")
        print("5. Transferir Dinero")
        print("6. Consultar el Saldo Actual")
        print("7. Ver Historial de Transacciones")
        print("8. Salir del Cajero Automatico Moderno")

        # Select the option of the menu to made an operation
        option = int(input("Seleccione una Opcion del Cajero Automatico: "))

        # Start the modern automated teller machine simulator
        options_menu(option)