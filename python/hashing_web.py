
import hashlib


def execute_hashing(message, algorithm):
    algorithm = algorithm.lower().strip()

    if algorithm == "md5":
        return hashlib.md5(message.encode()).hexdigest()

    elif algorithm == "sha256":
        return hashlib.sha256(message.encode()).hexdigest()

    elif algorithm == "sha512":
        return hashlib.sha512(message.encode()).hexdigest()

    else:
        raise ValueError("Invalid hashing algorithm")
