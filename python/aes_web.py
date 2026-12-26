from aes import encrypt_message, decrypt_message


def execute_aes(message, key, operation):

    if operation == "encrypt":
        return encrypt_message(message, key)

    elif operation == "decrypt":
        return decrypt_message(message, key)

    else:
        raise ValueError("Invalid operation")