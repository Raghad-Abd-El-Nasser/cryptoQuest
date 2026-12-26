
def text_to_numbers(text):
    return [ord(c) - ord('A') for c in text.upper()]


def numbers_to_text(numbers):
    return ''.join(chr(n % 26 + ord('A')) for n in numbers)


def matrix_multiply(matrix, vector):
    return [
        (matrix[0][0] * vector[0] +
         matrix[0][1] * vector[1]) % 26,
        (matrix[1][0] * vector[0] +
         matrix[1][1] * vector[1]) % 26
    ]


def mod_inverse(det):
    for i in range(26):
        if (det * i) % 26 == 1:
            return i
    return None


def inverse_matrix(key):
    a, b = key[0]
    c, d = key[1]

    det = (a * d - b * c) % 26
    inv_det = mod_inverse(det)

    if inv_det is None:
        return None

    return [
        [(d * inv_det) % 26, (-b * inv_det) % 26],
        [(-c * inv_det) % 26, (a * inv_det) % 26]
    ]


def encryption(plaintext, key):
    text = ''.join(c for c in plaintext.upper() if c.isalpha())

    if len(text) % 2 != 0:
        text += 'X'

    numbers = text_to_numbers(text)
    encrypted = []

    for i in range(0, len(numbers), 2):
        block = numbers[i:i+2]
        encrypted.extend(matrix_multiply(key, block))

    return numbers_to_text(encrypted)


def decryption(ciphertext, key):
    inv_key = inverse_matrix(key)

    if inv_key is None:
        raise ValueError("Invalid Hill key!")

    numbers = text_to_numbers(ciphertext)

    if len(numbers) % 2 != 0:
        raise ValueError("Message length must be even.")

    decrypted = []

    for i in range(0, len(numbers), 2):
        block = numbers[i:i+2]
        decrypted.extend(matrix_multiply(inv_key, block))

    return numbers_to_text(decrypted)


def execute_hill(message, operation, key_text):
    values = [int(x.strip()) for x in key_text.split(",")]

    if len(values) != 4:
        raise ValueError("Enter 4 numbers separated by commas.")

    key = [
        values[:2],
        values[2:]
    ]

    if operation == "encrypt":
        return encryption(message, key)

    elif operation == "decrypt":
        return decryption(message, key)

    else:
        raise ValueError("Invalid operation")
