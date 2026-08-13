from cryptography.fernet import Fernet

#Create a secret key
key = Fernet.generate_key()
cipher = Fernet(key)

#Read the file
with open("notes.txt", "rb") as f:
    data = f.read()

#Encrypt the file
encrypted = cipher.encrypt(data)

#Save the encrypted file
with open("notes_encrypted.txt", "wb") as f:
    f.write(encrypted)

print("File encrypted successfully!")