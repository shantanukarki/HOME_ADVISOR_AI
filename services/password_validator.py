import re


class PasswordValidator:

    @staticmethod
    def validate(password):

        if len(password) < 8:
            return "Password must contain at least 8 characters."

        if not re.search(r"[A-Z]", password):
            return "Password must contain one uppercase letter."

        if not re.search(r"[a-z]", password):
            return "Password must contain one lowercase letter."

        if not re.search(r"\d", password):
            return "Password must contain one number."

        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            return "Password must contain one special character."

        return None