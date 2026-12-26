def encryption(text, key):
    result = ""

    for char in text:
        result += chr((ord(char) - ord('A') + key) % 26 + ord('A'))

    return result


def decryption(text, key):
    result = ""

    for char in text:
        result += chr((ord(char) - ord('A') - key) % 26 + ord('A'))

    return result

while True:
    print("\n1. Encryption")
    print("2. Decryption")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        key = int(input("Enter key: "))
        plain_text = input("Enter plain text: ")

        print("Cipher text:", encryption(plain_text, key))

    elif choice == "2":
        key = int(input("Enter key: "))
        cipher_text = input("Enter cipher text: ")

        print("Plain text:", decryption(cipher_text, key))

    elif choice == "3":
        break

    else:
        print("Wrong choice")