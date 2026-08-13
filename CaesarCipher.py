def caesar_encrypt(text, shift):
    result=""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ors('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char # Keep spaces/punctuation
    return result
        
message = "HELLO WORLD"
encrypted = caesar_encrypt(message, 3)
print("Original:", message)
print("Encypted:", encrypted)