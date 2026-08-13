from cryptography.fernet import Fernet
#Create a secret key
key = Fernet.generate_key()
cipher = Fernet(key)

#Encypt the message
message = b"Meet me at 5 PM"
encrypted = cipher.encrypt(message)

print("Encrypted:", encrypted)

#Decrypt the message
decrypted = cipher.decrypt(encrypted)

print("Decrypted:", decrypted.decode())