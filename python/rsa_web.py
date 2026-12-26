
import math


def is_prime(num):
    if num < 2:
        return False

    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False

    return True


def encryption(message, e, n):
    encrypted = []

    for char in message:
        encrypted.append(pow(ord(char), e, n))

    return encrypted


def decryption(cipher, d, n):
    decrypted = ""

    for num in cipher:
        decrypted += chr(pow(num, d, n))

    return decrypted


def execute_rsa(message, key, operation):
    values = [int(x.strip()) for x in key.split(",")]

    if operation == "encrypt":
        if len(values) != 3:
            raise ValueError("Enter p,q,e")

        p, q, e = values

        if not is_prime(p) or not is_prime(q) or p == q:
            raise ValueError("p and q must be different prime numbers")

        n = p * q
        phi = (p - 1) * (q - 1)

        if not (1 < e < phi) or math.gcd(e, phi) != 1:
            raise ValueError("Invalid public key e")

        if any(ord(char) >= n for char in message):
            raise ValueError("Choose larger prime numbers")

        return encryption(message, e, n)

    elif operation == "decrypt":
        if len(values) != 4:
            raise ValueError("Enter p,q,d,e")

        p, q, d, e = values

        if not is_prime(p) or not is_prime(q) or p == q:
            raise ValueError("Invalid prime numbers")

        n = p * q
        phi = (p - 1) * (q - 1)

        if not (1 < d < phi and 1 < e < phi):
            raise ValueError("Invalid keys")

        if math.gcd(e, phi) != 1 or (e * d) % phi != 1:
            raise ValueError("Invalid RSA key pair")

        try:
            cipher = [int(x) for x in message.replace(",", " ").split()]
        except ValueError:
            raise ValueError("Invalid encrypted numbers")

        if any(num < 0 or num >= n for num in cipher):
            raise ValueError("Invalid encrypted numbers")

        return decryption(cipher, d, n)

    else:
        raise ValueError("Invalid operation")
