
import secrets
import string

length = int(input("Enter password length (minimum 4): "))

if length < 4:
    print("Password length must be at least 4.")

else:
    characters = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]

    all_characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    for i in range(length - 4):
        characters.append(secrets.choice(all_characters))

    # Shuffle the characters securely
    secrets.SystemRandom().shuffle(characters)

    password = "".join(characters)

    print("\nGenerated Password:", password)
    print("Password Length:", len(password))
