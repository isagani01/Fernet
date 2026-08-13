def reverse_encrypt(text):
    return text[::-1]
    
message = "SECURITY"
encrypted = reverse_encrypt(message)
print("Original:", message)
print("Encrypted:", encrypted)