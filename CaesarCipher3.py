def substitution_encrypt(text):
    mapping = {'a':'@','e':'#','i':'!','o':'$','u':'%'}
    result = ""
    for char in text.lower():
        result += mapping.get(char, char)
    return result
    
message = "information security"
encrypted = substitution_encrypt(message)
print("Original:", message)
print("Encrypted:", encrypted)