'''
1.) Create Random Key
2.) XOR the key with the plaintext to create the ciphertext
3.) XOR the key with the ciphertext to retrieve the plaintext'''

import os

def create_random_key(length):
    '''Creates a random key of the specified length'''
    return os.urandom(length)

def xor_encrypt(plaintext, key):
    '''Encrypts the plaintext using XOR with the provided key'''
    if len(plaintext) != len(key):
        raise ValueError("Key must be the same length as plaintext")
    return bytes(a ^ b for a, b in zip(plaintext, key))

def xor_decrypt(ciphertext, key):
    '''Decrypts the ciphertext using XOR with the provided key'''
    if len(ciphertext) != len(key):
        raise ValueError("Key must be the same length as ciphertext")
    return bytes(a ^ b for a, b in zip(ciphertext, key))

encocde_string = "Hello World".encode("utf-8")
key = create_random_key(len(encocde_string))

ciphertext = xor_encrypt(encocde_string, key)
print("Ciphertext:", ciphertext)
decrypted_string = xor_decrypt(ciphertext, key)
print("Decrypted String:", decrypted_string.decode("utf-8"))
