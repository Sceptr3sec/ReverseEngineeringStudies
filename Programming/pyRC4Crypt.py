def rc4(key, data):
    """
    RC4 encryption and decryption.
    The same function works for both because it's a symmetric stream cipher.
    """
    # 1. Key-Scheduling Algorithm (KSA)
    # Initialize the permutation S to identity (0 to 255)
    S = list(range(256))
    j = 0
    key = [ord(c) for c in key] if isinstance(key, str) else list(key)
    key_length = len(key)

    for i in range(256):
        # Mathematical mixing based on the key
        j = (j + S[i] + key[i % key_length]) % 256
        S[i], S[j] = S[j], S[i]  # Swap S[i] and S[j]

    # 2. Pseudo-Random Generation Algorithm (PRGA)
    # Generate the keystream and XOR it with the data
    i = 0
    j = 0
    res = []
    for byte in (data.encode() if isinstance(data, str) else data):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]  # Swap
        
        # Determine the keystream byte
        keystream_byte = S[(S[i] + S[j]) % 256]
        
        # XOR operation to encrypt/decrypt
        res.append(byte ^ keystream_byte)
        
    return bytes(res)

# Example Usage
key = "SecretKey"
plaintext = "Hello World"

# Encrypt
ciphertext = rc4(key, plaintext)
print(f"Ciphertext (hex): {ciphertext.hex().upper()}")

# Decrypt
decrypted = rc4(key, ciphertext).decode()
print(f"Decrypted text: {decrypted}")
