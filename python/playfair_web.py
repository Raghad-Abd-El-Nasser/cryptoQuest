from playfair import create_matrix, encryption, decryption


def execute_playfair(message, key, operation):
    matrix = create_matrix(key)

    if operation == "encrypt":
        return encryption(message, matrix)

    elif operation == "decrypt":
        return decryption(message, matrix)

    else:
        raise ValueError("Invalid operation")