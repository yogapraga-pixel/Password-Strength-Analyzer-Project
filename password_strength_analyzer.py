import re
import itertools

# -------------------------------
# PASSWORD STRENGTH ANALYZER
# -------------------------------

def analyze_password(password):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password is too short")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("No uppercase letters")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("No lowercase letters")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("No numbers")

    if re.search(r"[!@#$%^&*()_+=\-{}[\]:;'\"|\\,.<>?/]", password):
        score += 1
    else:
        feedback.append("No special characters")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback


# -------------------------------
# WORDLIST GENERATOR
# -------------------------------

def generate_wordlist(inputs):
    variations = []

    for word in inputs:
        variations.append(word)
        variations.append(word.lower())
        variations.append(word.upper())
        variations.append(word.capitalize())
        variations.append(word + "123")
        variations.append(word + "2024")
        variations.append(word.replace("a", "@").replace("o", "0"))

    combinations = itertools.permutations(variations, 2)
    final_words = set(["".join(combo) for combo in combinations])

    return final_words


# -------------------------------
# MAIN PROGRAM
# -------------------------------

def main():
    print("=== Password Strength Analyzer ===")
    password = input("Enter a password to analyze: ")

    strength, feedback = analyze_password(password)

    print(f"\nPassword Strength: {strength}")
    if feedback:
        print("Feedback:")
        for f in feedback:
            print(f"- {f}")

    print("\n=== Custom Wordlist Generator ===")
    name = input("Enter name (optional): ")
    year = input("Enter year (optional): ")
    pet = input("Enter pet name (optional): ")

    user_inputs = [x for x in [name, year, pet] if x]

    if user_inputs:
        wordlist = generate_wordlist(user_inputs)
        with open("custom_wordlist.txt", "w") as f:
            for word in wordlist:
                f.write(word + "\n")
        print("Wordlist generated and saved as custom_wordlist.txt")
    else:
        print("No inputs given. Wordlist not generated.")

if __name__ == "__main__":
    main()
