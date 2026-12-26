# 1. Convert Text to Numbers
def text_to_numbers(text):
    return [ord(c) - ord('A') for c in text.upper()]


# 2. Convert Numbers to Text
def numbers_to_text(numbers):
    return ''.join(chr(n % 26 + ord('A')) for n in numbers)


# 3. Matrix Multiplication
def matrix_multiply(matrix, vector):
    return [
        (matrix[0][0] * vector[0] +
         matrix[0][1] * vector[1]) % 26,

        (matrix[1][0] * vector[0] +
         matrix[1][1] * vector[1]) % 26
    ]


# 4. Modular Inverse
def mod_inverse(det):
    for i in range(26):
        if (det * i) % 26 == 1:
            return i
    return None


# 5. Find Inverse Matrix
def inverse_matrix(key):

    a, b = key[0]
    c, d = key[1]

    det = (a*d - b*c) % 26

    inv_det = mod_inverse(det)

    if inv_det is None:
        return None

    return [
        [(d * inv_det) % 26, (-b * inv_det) % 26],
        [(-c * inv_det) % 26, (a * inv_det) % 26]
    ]


# 6. Encryption
def encryption(plaintext, key):

    text = ''.join(
        c for c in plaintext.upper() if c.isalpha()
    )

    if len(text) % 2 != 0:
        text += 'X'

    numbers = text_to_numbers(text)

    encrypted = []

    for i in range(0, len(numbers), 2):

        block = numbers[i:i+2]

        result = matrix_multiply(key, block)

        encrypted.extend(result)

    return numbers_to_text(encrypted)


# 7. Decryption
def decryption(ciphertext, key):

    inv_key = inverse_matrix(key)

    if inv_key is None:
        return "Invalid Key!"

    numbers = text_to_numbers(ciphertext)

    decrypted = []

    for i in range(0, len(numbers), 2):

        block = numbers[i:i+2]

        result = matrix_multiply(inv_key, block)

        decrypted.extend(result)

    return numbers_to_text(decrypted)


# 8. Main Program
key = [
    [3, 3],
    [2, 5]
]

message = input("Enter message: ")

cipher = encryption(message, key)

print("Encrypted:", cipher)

plain = decryption(cipher, key)

print("Decrypted:", plain)