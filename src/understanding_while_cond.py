VALID_PIN = "1234" # UPPER SNAKE CASE
MAX_ATTEMPTS = 3
attempt = 0 
while attempt < MAX_ATTEMPTS:
    user_pin = input("Ingrese su PIN: ")
    if user_pin == VALID_PIN:
        print("Bienvenido")
        break
    else: 
        attempt += 1
        remaining_attempts = MAX_ATTEMPTS - attempt
        if remaining_attempts > 0:
            print(f"PIN incorrecto. Te qudedan {remaining_attempts} intentos")
        else:
            print("Has superado el maximo de intentos")