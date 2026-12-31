# Import account object to store the user account data
from account import Account

# Create a dictionary to store the account data register
accounts = {}

# Enter data to register in the modern automated teller machine simulator
def register_account(first_name, last_name, email, rut, pin):

    # If the "@" it's not there in the email
    if "@" not in email:

        # Indicate that the "@" must be in the email
        print('Debe indicar el "@" en el email')

    # If the rut is major to the 9 digits
    elif rut > 9:

        # Indicate that the rut must be of 9 digits
        print('El RUT debe ser de 9 digitos')

    # If the pin is minor to the 6 digits
    elif pin < 6:

        # Indicate that the pin must be of 6 digits
        print('El PIN debe tener 6 digitos')

    # If the all data is correct
    else:

        # Create an account
        user = Account(first_name=first_name, last_name=last_name, email=email, rut=rut, pin=pin)

        # Save the newly created account
        accounts.update({
            "Nombre": user.first_name,
            "Apellido": user.last_name,
            "Email": user.email,
            "RUT": user.rut,
            "PIN": user.pin
        })

        # Indicate that the account was created successfully
        print('La cuenta fue creada correctamente')

# Enter data to login account
def login_account(enter_email, enter_pin):

    # Loop through each account in accounts registered
    for account in accounts.values():
        
        # If the email and pin is incorrect
        if enter_email != account["Email"] and enter_pin != account["PIN"]:

            # Indicate that the email and pin is incorrect
            print("El email y el PIN son incorrectos")

        # If the email and pin is correct
        else:

            # Indicate that the email and pin is correct
            print("Sesion iniciada correctamente")