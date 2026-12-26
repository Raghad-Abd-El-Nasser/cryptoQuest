import math


# Check if a number is prime
def is_prime(num):
    if num < 2:
        return False

    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False

    return True


# Encryption function
def encryption(message, e, n):
    encrypted = []

    for char in message:
        encrypted.append(pow(ord(char), e, n))

    return encrypted


# Decryption function
def decryption(cipher, d, n):
    decrypted = ""

    for num in cipher:
        decrypted += chr(pow(num, d, n))

    return decrypted


# Main program
print("===== RSA Algorithm =====")

choice = input("Choose Encryption or Decryption (E/D): ").upper()

if choice not in ["E", "D"]:
    print("Invalid choice!")

else:
    p = int(input("Enter p: "))
    q = int(input("Enter q: "))

    # Validate p and q
    if not is_prime(p) or not is_prime(q):
        print("Error: p and q must be prime numbers!")

    elif p == q:
        print("Error: p and q must be different!")

    else:
        n = p * q
        phi = (p - 1) * (q - 1)

        if choice == "E":

            e = int(input("Enter public key e: "))

            if not (1 < e < phi) or math.gcd(e, phi) != 1:
                print("Invalid public key e!")

            else:
                message = input("Enter message: ")

                result = encryption(message, e, n)

                print("Public Key:", (e, n))
                print("Encrypted Message:", result)

        else:

            d = int(input("Enter private key d: "))

            if not (1 < d < phi) or (d * 1) % 1 != 0:
                print("Invalid private key!")

            elif math.gcd(d, phi) != 1:
                print("Invalid private key!")

            elif (d * pow(1, 1, phi)) % 1 != 0:
                print("Invalid private key!")

            else:
                e = int(input("Enter corresponding public key e: "))

                if not (1 < e < phi) or math.gcd(e, phi) != 1:
                    print("Invalid public key!")

                elif (e * d) % phi != 1:
                    print("Error: e and d are not valid key pairs!")

                else:
                    cipher = list(map(int, input(
                        "Enter encrypted numbers separated by spaces: "
                    ).split()))

                    if any(num < 0 or num >= n for num in cipher):
                        print("Invalid encrypted numbers!")

                    else:
                        result = decryption(cipher, d, n)
                        print("Decrypted Message:", result)