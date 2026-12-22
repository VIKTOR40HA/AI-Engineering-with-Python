class PasswordTooShortError(Exception):
    pass


class PasswordTooCommonError(Exception):
    pass


class PasswordNoSpecialCharactersError(Exception):
    pass


class PasswordContainsSpacesError(Exception):
    pass


while True:
    password = input()

    if password == "Done":
        break

    if len(password) < 8:
        raise PasswordTooShortError(
            "Password must contain at least 8 characters"
        )

    if " " in password:
        raise PasswordContainsSpacesError(
            "Password must not contain empty spaces"
        )

    special_characters = "@*&%"

    has_digit = any(char.isdigit() for char in password)
    has_letter = any(char.isalpha() for char in password)
    has_special = any(char in special_characters for char in password)

    if not has_digit or not has_letter or not has_special:
        raise PasswordTooCommonError(
            "Password must be a combination of digits, letters, and special characters"
        )

    print("Password is valid")