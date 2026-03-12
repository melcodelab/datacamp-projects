import re

def validate_name(name: str) -> bool:
    """
    Name validation function that checks if the name is valid using a regular expression. The name must contain only letters (including accented characters), spaces, hyphens, or apostrophes, and must be between 2 and 50 characters long.

    Args:
        name (str): name to be validated

    Raises:
        ValueError: returns a ValueError if the name is not valid

    Returns:
        bool: returns true if the name is valid
    """

    pattern = r"^[a-zA-ZÀ-ÿ\s\-']+$"

    if (not isinstance(name, str) and 
        not re.match(pattern, name) and 
        len(name) < 2 or len(name) > 50):
        raise ValueError("Nome inválido: o nome deve conter apenas letras, espaços, hífens ou apóstrofos, e deve ter entre 2 e 50 caracteres.")
        
    return True

def validate_email(email: str) -> bool:
    """
    Email validation function that checks if the email is in a valid format using a regular expression.

    Args:
        email (str): email to be validated

    Raises:
        ValueError: if the email is not valid

    Returns:
        bool: return true if the email is valid
    """
    
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$' # Expressão regular para validar o formato do email
    
    if not re.match(pattern, email) is not None:
        raise ValueError("Email inválido: por favor insira um email válido.")
    
    return True

def validate_password(password: str) -> bool:
    """
    Password validation function that checks if the password is valid. The password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, one number, and one special character.

    Args:
        password (str): password to be validated

    Raises:
        ValueError: if the password is not valid returns a ValueError with the reason why the password is not valid

    Returns:
        bool: returns true if the password is valid
    """

    if len(password) < 8:
        raise ValueError("Senha deve ter pelo menos 8 caracteres.")

    if not re.search(r'[A-Z]', password):
        raise ValueError("Senha deve conter pelo menos uma letra maiúscula.")

    if not re.search(r'[a-z]', password):
        raise ValueError("Senha deve conter pelo menos uma letra minúscula.")

    if not re.search(r'[0-9]', password):
        raise ValueError("Senha deve conter pelo menos um número.")

    if not re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:\'",./<>?]', password):
        raise ValueError("Senha deve conter pelo menos um caractere especial (ex: !@#$%^&* etc.).")

    return True