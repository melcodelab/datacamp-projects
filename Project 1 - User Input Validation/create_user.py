from validate_functions import validate_name, validate_email, validate_password

def validate_user_input(name: str, email: str, password: str) -> bool:
    """
    Validates user input by calling the validate_name, validate_email, and validate_password functions. If any of the validation functions raise a ValueError, this function will catch it and print the error message, then return false. If all validation functions pass, this function will return true.

    Args:
        name (str): name of user to be validated
        email (str): email of user to be validated
        password (str): password of user to be validated

    Returns:
        bool: returns true if all inputs are valid, otherwise returns false and prints the error message
    """

    try:
        validate_name(name)
        validate_email(email)
        validate_password(password)
        return True
    except ValueError as e:
        print(f"Erro de validação: {e}")
        return False

def create_user(name: str, email: str, password: str) ->  None | dict[str, str]:
    """
    Creates a user by validating the input using the validate_user_input function. If the input is valid, it creates a dictionary with the user's information and returns it. If the input is not valid, it catches the ValueError and prints the error message, then returns None.

    Args:
        name (str): name of user
        email (str): email of user 
        password (str): password of user

    Returns:
        None | dict[string, string]: returns a dictionary with the user's information if the input is valid, otherwise returns None and prints the error message
    """

    try:
        if validate_user_input(name, email, password):
            user = {
                "name": name.title(),
                "email": email.lower(),
                "password": password
            }

            return f"Usuário criado com sucesso: {user}"
    except ValueError as e:
        print(f"Erro ao criar usuário: {e}")
        return None

if __name__ == "__main__":
    name = input("Digite seu nome: ")
    email = input("Digite seu email: ")
    password = input("Digite sua senha: ")
    result = create_user(name, email, password)
    print(result)