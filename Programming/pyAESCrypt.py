from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def encrypt_data(data, key):
    # AES-GCM is recommended for both encryption and authenticity
    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(data.encode('utf-8'))
    # Return nonce, tag, and ciphertext (all needed for decryption)
    return cipher.nonce, tag, ciphertext

def decrypt_data(nonce, tag, ciphertext, key):
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    try:
        # Decrypts and verifies the authenticity tag
        plaintext = cipher.decrypt_and_verify(ciphertext, tag)
        return plaintext.decode('utf-8')
    except ValueError:
        return "Decryption failed: Key is incorrect or data has been tampered with."

# --- Usage ---
# Key must be 16, 24, or 32 bytes long for AES-128, 192, or 256
key = get_random_bytes(32) 
message = "Top secret message"

# Encrypt
nonce, tag, ciphertext = encrypt_data(message, key)
print(f"Ciphertext (hex): {ciphertext.hex()}")

# Decrypt
decrypted_message = decrypt_data(nonce, tag, ciphertext, key)
print(f"Decrypted: {decrypted_message}")
