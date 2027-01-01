# Create a dictionary to store the account data register
accounts = {}

# Enter data to register in the modern automated teller machine simulator
def register_account(first_name, last_name, email, rut, pin):

    # If the "@" it's not there in the email
    if "@" not in email:

        # Indicate that the "@" must be in the email
        print('Debe indicar el "@" en el email')

    # If the rut is major to the 9 digits
    elif len(str(rut)) > 9:

        # Indicate that the rut must be of 9 digits
        print('El RUT debe ser de 9 digitos')

    # If the pin is minor to the 6 digits
    elif len(str(pin)) != 6:

        # Indicate that the pin must be of 6 digits
        print('El PIN debe tener 6 digitos')

    # If the all data is correct
    else:

        # Save the newly created account
        accounts.update({
            "Nombre": first_name,
            "Apellido": last_name,
            "Email": email,
            "RUT": rut,
            "PIN": pin
        })

        # Indicate that the account was created successfully
        print('La cuenta fue creada correctamente')
        return accounts["Nombre"]

# Enter data to login account
def login_account(email, pin):

    # If the email and pin is incorrect
    if email != accounts["Email"] or pin != accounts["PIN"]:

        # Indicate that the email and pin is incorrect
        print("El email y el PIN son incorrectos")
        return None

    # If the email and pin is correct
    else:

        # Indicate that the email and pin is correct
        print("Sesion Iniciada correctamente")
        return accounts["Nombre"]