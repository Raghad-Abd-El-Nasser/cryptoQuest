def shift_text(text, key):
    result = ""

    for char in text:
        if 'A' <= char <= 'Z':
            result += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
        elif 'a' <= char <= 'z':
            result += chr((ord(char) - ord('a') + key) % 26 + ord('a'))
        else:
            result += char

    return result


def encryption(text, key):
    return shift_text(text, key)


def decryption(text, key):
    return shift_text(text, -key)
