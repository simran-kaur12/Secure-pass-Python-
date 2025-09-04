import re
from enum import Enum, auto

# Enum for password strength
class PasswordStrength(Enum):
    WEAK = auto()
    MEDIUM = auto()
    STRONG = auto()

# Load common passwords
with open("commonpasswords.txt") as f:
    COMMON_PASSWORDS = set(line.strip() for line in f)

# Function to estimate entropy (basic)
def estimate_entropy(password: str) -> float:
    pool = 0
    if re.search(r"[a-z]", password): pool += 26
    if re.search(r"[A-Z]", password): pool += 26
    if re.search(r"\d", password): pool += 10
    if re.search(r"[^A-Za-z\d]", password): pool += 32  # common symbols
    return len(password) * (pool.bit_length())

# Determine password strength
def get_password_strength(password: str) -> PasswordStrength:
    if password in COMMON_PASSWORDS:
        return PasswordStrength.WEAK

    if len(password) < 6:
        return PasswordStrength.WEAK

    strong_regex = re.compile(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z\d]).{8,}$')
    medium_regex = re.compile(r'^(?=.*[A-Za-z])(?=.*\d).{6,}$')

    if strong_regex.match(password):
        return PasswordStrength.STRONG
    elif medium_regex.match(password):
        return PasswordStrength.MEDIUM
    else:
        return PasswordStrength.WEAK

# CLI Interface
if __name__ == "__main__":
    while True:
        pwd = input("Enter password (or 'exit' to quit): ")
        if pwd.lower() == "exit":
            break

        strength = get_password_strength(pwd)
        entropy = estimate_entropy(pwd)

        print(f"Password Strength: {strength.name}")
        print(f"Estimated Entropy: {entropy:.2f} bits")
        if pwd in COMMON_PASSWORDS:
            print("Warning: This is a common password! 🔴")
        print("-" * 40)
