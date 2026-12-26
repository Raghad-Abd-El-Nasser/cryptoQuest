
def encryption(text, key):
    result = ""

    for char in text:
        result += chr(
            (ord(char) - ord('A') + key) % 26 + ord('A')
        )

    return result


def decryption(text, key):
    result = ""

    for char in text:
        result += chr(
            (ord(char) - ord('A') - key) % 26 + ord('A')
        )

    return result
