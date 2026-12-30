
import getpass
def check_length(pw):
    if len(pw) >= 16:
        return 3
    elif len(pw) >= 12:
        return 2
    elif len(pw) >= 8:
        return 1
    return 0


def check_lowercase(pw):
    return any(c.islower() for c in pw)

def check_uppercase(pw):
    return any(c.isupper() for c in pw)

def check_digits(pw):
    return any(c.isdigit() for c in pw)

def check_symbols(pw):
    return any(not c.isalnum() and not c.isspace() for c in pw)

def analyze_password(pw):
    score = check_length(pw)

    checks = {
        "lowercase": check_lowercase(pw),
        "uppercase": check_uppercase(pw),
        "digits": check_digits(pw),
        "symbols": check_symbols(pw)
    }

    score += sum(checks.values())

    if score <= 3:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    else:
        strength = "Strong"

    tips = []

    if len(pw) < 12:
        tips.append("Use at least 12 characters.")

    if not checks["lowercase"]:
        tips.append("Add at least one lowercase letter.")

    if not checks["uppercase"]:
        tips.append("Add at least one uppercase letter.")

    if not checks["digits"]:
        tips.append("Add at least one digit.")

    if not checks["symbols"]:
        tips.append("Add at least one special symbol.")

    return score, strength, tips


def main():
    print("=" * 40)
    print("       PASSGUARD PASSWORD CHECKER")
    print("=" * 40)

    password = getpass.getpass("Enter password: ")

    if not password:
        print("\nPlease enter a password.")
        return

    score, strength, tips = analyze_password(password)

    print("\n========== RESULTS ==========")
    print(f"Password Strength : {strength.upper()}")
    print(f"Password Score    : {score}/7")

    if tips:
        print("\nSuggestions:")
        for tip in tips:
            print(f"[!] {tip}")
    else:
        print("\n[+] All password rules passed!")

    print("=" * 40)


if __name__ == "__main__":
    main()

