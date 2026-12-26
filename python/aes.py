# AES Encryption and Decryption
# AES-128 From Scratch
# No external libraries required

S_BOX = [
0x63,0x7c,0x77,0x7b,0xf2,0x6b,0x6f,0xc5,0x30,0x01,0x67,0x2b,0xfe,0xd7,0xab,0x76,
0xca,0x82,0xc9,0x7d,0xfa,0x59,0x47,0xf0,0xad,0xd4,0xa2,0xaf,0x9c,0xa4,0x72,0xc0,
0xb7,0xfd,0x93,0x26,0x36,0x3f,0xf7,0xcc,0x34,0xa5,0xe5,0xf1,0x71,0xd8,0x31,0x15,
0x04,0xc7,0x23,0xc3,0x18,0x96,0x05,0x9a,0x07,0x12,0x80,0xe2,0xeb,0x27,0xb2,0x75,
0x09,0x83,0x2c,0x1a,0x1b,0x6e,0x5a,0xa0,0x52,0x3b,0xd6,0xb3,0x29,0xe3,0x2f,0x84,
0x53,0xd1,0x00,0xed,0x20,0xfc,0xb1,0x5b,0x6a,0xcb,0xbe,0x39,0x4a,0x4c,0x58,0xcf,
0xd0,0xef,0xaa,0xfb,0x43,0x4d,0x33,0x85,0x45,0xf9,0x02,0x7f,0x50,0x3c,0x9f,0xa8,
0x51,0xa3,0x40,0x8f,0x92,0x9d,0x38,0xf5,0xbc,0xb6,0xda,0x21,0x10,0xff,0xf3,0xd2,
0xcd,0x0c,0x13,0xec,0x5f,0x97,0x44,0x17,0xc4,0xa7,0x7e,0x3d,0x64,0x5d,0x19,0x73,
0x60,0x81,0x4f,0xdc,0x22,0x2a,0x90,0x88,0x46,0xee,0xb8,0x14,0xde,0x5e,0x0b,0xdb,
0xe0,0x32,0x3a,0x0a,0x49,0x06,0x24,0x5c,0xc2,0xd3,0xac,0x62,0x91,0x95,0xe4,0x79,
0xe7,0xc8,0x37,0x6d,0x8d,0xd5,0x4e,0xa9,0x6c,0x56,0xf4,0xea,0x65,0x7a,0xae,0x08,
0xba,0x78,0x25,0x2e,0x1c,0xa6,0xb4,0xc6,0xe8,0xdd,0x74,0x1f,0x4b,0xbd,0x8b,0x8a,
0x70,0x3e,0xb5,0x66,0x48,0x03,0xf6,0x0e,0x61,0x35,0x57,0xb9,0x86,0xc1,0x1d,0x9e,
0xe1,0xf8,0x98,0x11,0x69,0xd9,0x8e,0x94,0x9b,0x1e,0x87,0xe9,0xce,0x55,0x28,0xdf,
0x8c,0xa1,0x89,0x0d,0xbf,0xe6,0x42,0x68,0x41,0x99,0x2d,0x0f,0xb0,0x54,0xbb,0x16
]

INV_S_BOX = [0] * 256

for i in range(256):
    INV_S_BOX[S_BOX[i]] = i

RCON = [
0x00,0x01,0x02,0x04,0x08,
0x10,0x20,0x40,0x80,0x1B,0x36
]


# Multiply by 2
def xtime(x):
    x <<= 1
    if x & 0x100:
        x ^= 0x11B
    return x & 0xFF


# Convert block to 4x4 state
def bytes_to_state(block):
    return [
        [block[row + 4 * col] for col in range(4)]
        for row in range(4)
    ]


# Convert state to bytes
def state_to_bytes(state):
    return bytes(
        state[row][col]
        for col in range(4)
        for row in range(4)
    )


# AddRoundKey
def add_round_key(state, key):
    for row in range(4):
        for col in range(4):
            state[row][col] ^= key[row][col]


# SubBytes
def sub_bytes(state):
    for row in range(4):
        for col in range(4):
            state[row][col] = S_BOX[state[row][col]]


# Inverse SubBytes
def inv_sub_bytes(state):
    for row in range(4):
        for col in range(4):
            state[row][col] = INV_S_BOX[state[row][col]]


# ShiftRows
def shift_rows(state):
    for row in range(1, 4):
        state[row] = state[row][row:] + state[row][:row]


# Inverse ShiftRows
def inv_shift_rows(state):
    for row in range(1, 4):
        state[row] = state[row][-row:] + state[row][:-row]


# MixColumns
def mix_columns(state):
    for col in range(4):
        a, b, c, d = [state[row][col] for row in range(4)]

        total = a ^ b ^ c ^ d

        state[0][col] ^= total ^ xtime(a ^ b)
        state[1][col] ^= total ^ xtime(b ^ c)
        state[2][col] ^= total ^ xtime(c ^ d)
        state[3][col] ^= total ^ xtime(d ^ a)


# Galois Field Multiplication
def gf_multiply(a, b):
    result = 0

    while b:
        if b & 1:
            result ^= a

        a = xtime(a)
        b >>= 1

    return result


# Inverse MixColumns
def inv_mix_columns(state):
    for col in range(4):
        a, b, c, d = [state[row][col] for row in range(4)]

        state[0][col] = (
            gf_multiply(a,14) ^ gf_multiply(b,11) ^
            gf_multiply(c,13) ^ gf_multiply(d,9)
        )

        state[1][col] = (
            gf_multiply(a,9) ^ gf_multiply(b,14) ^
            gf_multiply(c,11) ^ gf_multiply(d,13)
        )

        state[2][col] = (
            gf_multiply(a,13) ^ gf_multiply(b,9) ^
            gf_multiply(c,14) ^ gf_multiply(d,11)
        )

        state[3][col] = (
            gf_multiply(a,11) ^ gf_multiply(b,13) ^
            gf_multiply(c,9) ^ gf_multiply(d,14)
        )


# Key Expansion
def key_expansion(key):

    if len(key) != 16:
        raise ValueError("Key must be 16 bytes")

    words = [
        list(key[i:i+4])
        for i in range(0, 16, 4)
    ]

    for i in range(4, 44):

        temp = words[i-1].copy()

        if i % 4 == 0:

            # RotWord
            temp = temp[1:] + temp[:1]

            # SubWord
            temp = [S_BOX[x] for x in temp]

            # XOR with RCON
            temp[0] ^= RCON[i//4]

        new_word = [
            words[i-4][j] ^ temp[j]
            for j in range(4)
        ]

        words.append(new_word)

    round_keys = []

    for r in range(11):

        key_matrix = [[0]*4 for _ in range(4)]

        for col in range(4):
            for row in range(4):
                key_matrix[row][col] = words[r*4+col][row]

        round_keys.append(key_matrix)

    return round_keys


# AES Encryption
def aes_encrypt(block, round_keys):

    state = bytes_to_state(block)

    # Initial Round
    add_round_key(state, round_keys[0])

    # Main Rounds
    for r in range(1, 10):

        sub_bytes(state)
        shift_rows(state)
        mix_columns(state)
        add_round_key(state, round_keys[r])

    # Final Round
    sub_bytes(state)
    shift_rows(state)
    add_round_key(state, round_keys[10])

    return state_to_bytes(state)


# AES Decryption
def aes_decrypt(block, round_keys):

    state = bytes_to_state(block)

    add_round_key(state, round_keys[10])

    for r in range(9, 0, -1):

        inv_shift_rows(state)
        inv_sub_bytes(state)
        add_round_key(state, round_keys[r])
        inv_mix_columns(state)

    inv_shift_rows(state)
    inv_sub_bytes(state)
    add_round_key(state, round_keys[0])

    return state_to_bytes(state)


# Padding
def pad(data):
    amount = 16 - len(data) % 16
    return data + bytes([amount] * amount)


def unpad(data):
    amount = data[-1]

    if amount < 1 or amount > 16:
        raise ValueError("Invalid key or ciphertext")

    if data[-amount:] != bytes([amount] * amount):
        raise ValueError("Invalid key or ciphertext")

    return data[:-amount]


# Encryption Message
def encrypt_message(message, key):

    key = key.encode("utf-8")

    if len(key) != 16:
        raise ValueError("Key must be 16 bytes")

    round_keys = key_expansion(key)

    data = pad(message.encode("utf-8"))

    encrypted = b""

    for i in range(0, len(data), 16):
        encrypted += aes_encrypt(data[i:i+16], round_keys)

    return encrypted.hex()


# Decryption Message
def decrypt_message(cipher, key):

    key = key.encode("utf-8")

    if len(key) != 16:
        raise ValueError("Key must be 16 bytes")

    data = bytes.fromhex(cipher.strip())

    if not data or len(data) % 16 != 0:
        raise ValueError("Invalid ciphertext length")

    round_keys = key_expansion(key)

    decrypted = b""

    for i in range(0, len(data), 16):
        decrypted += aes_decrypt(data[i:i+16], round_keys)

    return unpad(decrypted).decode("utf-8")


# Main Program
def main():

    print("==============================")
    print(" AES ENCRYPTION AND DECRYPTION")
    print("==============================")

    while True:

        print("\nChoose an operation:")
        print("1. Encryption")
        print("2. Decryption")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            message = input("Enter plaintext: ")
            key = input("Enter 16-character key: ")

            try:
                result = encrypt_message(message, key)

                print("\nEncrypted Message:")
                print(result)

            except (ValueError, UnicodeError) as error:
                print("Error:", error)

        elif choice == "2":

            cipher = input("Enter ciphertext (HEX): ")
            key = input("Enter the same key: ")

            try:
                result = decrypt_message(cipher, key)

                print("\nDecrypted Message:")
                print(result)

            except (ValueError, UnicodeError) as error:
                print("Error:", error)

        elif choice == "3":

            print("Program closed.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()