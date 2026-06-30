def caesar_cipher(text, shift):
    result = ""

    for ch in text:
        if ch.isalpha():
            shift_base = 65 if ch.isupper() else 97
            result += chr((ord(ch) - shift_base + shift) % 26 + shift_base)
        else:
            result += ch

    return result

# Example
print(caesar_cipher("Hello World", 3))