import random
import string

chars = " " + string.ascii_letters + string.digits
chars = list(chars)
key = chars.copy()

random.shuffle(key)

print(f"chrs: {chars}")
print(f"key: {key}")

# Encryption

plain_text = input("Enter a message to be encrypted: ")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text += key[index]

print(f"Plain text: {plain_text}")
print(f"Cipher text: {cipher_text}")

# Decryption

cipher_text = input("Enter a message to be encrypted: ")
plain_text = ""

for letter in cipher_text:
    index = key.index(letter)
    plain_text += chars[index]

print(f"Cipher text: {cipher_text}")
print(f"Plain text: {plain_text}")
