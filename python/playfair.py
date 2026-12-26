
def create_matrix(key):
    key = key.upper().replace("J", "I")
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    letters = ""

    for char in key + alphabet:
        if char in alphabet and char not in letters:
            letters += char

    matrix = [
        list(letters[i:i+5])
        for i in range(0, 25, 5)
    ]

    return matrix


def find_position(matrix, ch):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == ch:
                return r, c

    raise ValueError(f"Character {ch} not found")


def prepare_text(text):
    text = text.upper().replace("J", "I")

    result = ""

    for char in text:
        if char.isalpha():
            result += char

    text = result
    result = ""
    i = 0

    while i < len(text):
        if i == len(text) - 1:
            result += text[i] + "X"
            break

        if text[i] == text[i+1]:
            filler = "Q" if text[i] == "X" else "X"
            result += text[i] + filler
            i += 1

        else:
            result += text[i] + text[i+1]
            i += 2

    return result


def encryption(plain_text, matrix):
    text = prepare_text(plain_text)
    result = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]

        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            result += matrix[r1][(c1+1) % 5]
            result += matrix[r2][(c2+1) % 5]

        elif c1 == c2:
            result += matrix[(r1+1) % 5][c1]
            result += matrix[(r2+1) % 5][c2]

        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


def decryption(cipher_text, matrix):
    cipher_text = cipher_text.upper().replace("J", "I")

    if len(cipher_text) % 2 != 0:
        return "Invalid cipher text"

    if any(not ch.isalpha() for ch in cipher_text):
        return "Invalid cipher text"

    result = ""

    for i in range(0, len(cipher_text), 2):
        a, b = cipher_text[i], cipher_text[i+1]

        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            result += matrix[r1][(c1-1) % 5]
            result += matrix[r2][(c2-1) % 5]

        elif c1 == c2:
            result += matrix[(r1-1) % 5][c1]
            result += matrix[(r2-1) % 5][c2]

        else:
            result += matrix[r1][c2]
            result += matrix[r2][c1]

    return result


def main():
    choice = input(
        "Choose 1 for encryption and 2 for decryption: "
    )

    key = input("Enter key: ")

    matrix = create_matrix(key)

    print("\nMatrix:")

    for row in matrix:
        print(row)

    if choice == "1":
        plain_text = input("Enter plain text: ")
        print("Encrypted text:", encryption(plain_text, matrix))

    elif choice == "2":
        cipher_text = input("Enter cipher text: ")
        print("Decrypted text:", decryption(cipher_text, matrix))

    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
