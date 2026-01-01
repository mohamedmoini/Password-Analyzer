import re
import random
import string


class PasswordAnalyzer:
    def __init__(self, password):
        self.password = password
        self.score = 0
        self.suggestions = []

    def check_length(self):
        if len(self.password) >= 12:
            self.score += 25
        elif len(self.password) >= 8:
            self.score += 15
            self.suggestions.append("Increase the password length to at least 12 characters.")
        else:
            self.suggestions.append("Password is too short. Minimum 8 characters required.")

    def check_uppercase(self):                        
        if any(c.isupper() for c in self.password):    
            self.score += 15
        else:
            self.suggestions.append("Add at least one uppercase letter.")        

    def check_lowercase(self):
        if any(c.islower() for c in self.password):
            self.score += 15         
        else:
            self.suggestions.append("Add at least one lowercase letter.")

    def check_digits(self):
        if any(c.isdigit() for c in self.password):
            self.score += 15
        else:
            self.suggestions.append("Add at least one number.")

    def check_special_chars(self):
        if re.search(r"[!@#$%^&*(),.?\":{}|<>]", self.password):
            self.score += 20
        else:
            self.suggestions.append("Add at least one special character (e.g., @, #, !, %).")

    def check_common_patterns(self):
        weak_patterns = ["123", "password", "qwerty", "abc", "111", "000"]
        for pattern in weak_patterns:
            if pattern in self.password.lower():
                self.suggestions.append(f"Avoid common patterns like '{pattern}'.")
                self.score -= 10
                break

    def analyze(self):
        self.score = 0
        self.suggestions = []

        self.check_length()
        self.check_uppercase()
        self.check_lowercase()
        self.check_digits()
        self.check_special_chars()
        self.check_common_patterns()

        self.score = max(0, min(self.score, 100))

        return self.score, self.suggestions

    def get_strength(self):
        """Returns readable strength text."""
        if self.score >= 80:
            return "Strong"
        elif self.score >= 50:
            return "Medium"
        return "Weak"


# -------- Password Generator (extra feature) -------- #

def generate_password(length=12):
    characters = (
        string.ascii_lowercase
        + string.ascii_uppercase
        + string.digits
        + "!@#$%^&*()"
    )

    password = "".join(random.choice(characters) for _ in range(length))
    return password
