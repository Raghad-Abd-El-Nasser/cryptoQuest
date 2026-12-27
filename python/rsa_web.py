import math


def is_prime(num):
    if num < 2:
        return False

    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False

    return True


def generate_keys(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)

    e = 2
    while e < phi:
        if math.gcd(e, phi) == 1:
            break
        e += 1

    d = 1
    while (d * e) % phi != 1:
        d += 1

    return e, d, n


def encryption(message, e, n):
    encrypted = []

    for char in message:
        encrypted.append(pow(ord(char), e, n))

    return encrypted


def decryption(encrypted, d, n):
    message = ""

    for num in encrypted:
        message += chr(pow(num, d, n))

    return message


def execute_rsa(message, key, operation):
    values = [int(x.strip()) for x in key.split(",")]

    if len(values) != 2:
        raise ValueError("Enter p,q to encrypt or d,n to decrypt")

    if operation == "encrypt":
        p, q = values

        if not is_prime(p) or not is_prime(q) or p == q:
            raise ValueError("p and q must be different prime numbers")

        if p * q <= 255:
            raise ValueError("p * q must be greater than 255")

        e, d, n = generate_keys(p, q)

        if any(ord(char) >= n for char in message):
            raise ValueError("Message contains characters too large for n")

        numbers = " ".join(str(x) for x in encryption(message, e, n))

        return (f"Public Key (e,n): {e},{n}\n"
                f"Private Key (d,n): {d},{n}\n"
                f"Encrypted message: {numbers}")

    elif operation == "decrypt":
        d, n = values
        numbers = [int(x) for x in message.replace(",", " ").split()]
        return decryption(numbers, d, n)

    else:
        raise ValueError("Invalid operation")
