import re

def is_valid_email(email):
    """
    Validates if the given string is a valid email address.
    Checks for presence of '@', domain name, and basic format.
    """
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

if __name__ == "__main__":
    email = input("Enter an email address to validate: ")
    if is_valid_email(email):
        print("Valid email address.")
    else:
        print("Invalid email address.")