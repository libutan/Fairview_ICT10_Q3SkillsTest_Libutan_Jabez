from pyscript import document #type: ignore

def contains_letters_and_numbers(password: str) -> bool: #This function checks if the password contains both letters and numbers
    has_letter = any(c.isalpha() for c in password)
    has_digit = any(c.isdigit() for c in password)
    return has_letter and has_digit

def account_creation(e=None): #This function is called when the user clicks the "Create Account" button. It validates the username and password and displays appropriate messages.
    username = document.getElementById("username").value or ""
    password = document.getElementById("password").value or ""

    username_length = len(username)
    password_length = len(password)

    # Clear previous error messages
    document.getElementById("username-error").innerHTML = ""
    document.getElementById("password-error").innerHTML = ""
    document.getElementById("output").innerHTML = ""

    # This condition checks if the username is at least 7 characters long and if the password is at least 10 characters long and contains both letters and numbers. If any of these conditions are not met, it displays appropriate error messages.
    if username_length < 7:
        document.getElementById("username-error").innerHTML = f"Username must be at least 7 characters long. Add {7 - username_length} more."
    if password_length < 10:
        document.getElementById("password-error").innerHTML = f"Password must be at least 10 characters long. Add {10 - password_length} more."
    if not contains_letters_and_numbers(password):
        document.getElementById("password-error").innerHTML += "<br>Password must contain both letters and numbers."

    # If all conditions are met, it displays a success message.
    if username_length >= 7 and password_length >= 10 and contains_letters_and_numbers(password):
        document.getElementById("output").innerHTML = "Account created successfully!"