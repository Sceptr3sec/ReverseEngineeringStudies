import math

def rsa_program(p, q, message):
    # 1. Calculate n and the totient (phi)
    n = p * q
    phi = (p - 1) * (q - 1)

    # 2. Choose public key exponent 'e'
    # 'e' must be coprime with phi
    e = 2
    while e < phi:
        if math.gcd(e, phi) == 1:
            break
        e += 1

    # 3. Calculate private key exponent 'd'
    # d is the modular multiplicative inverse of e (mod phi)
    d = pow(e, -1, phi)

    # 4. Encryption: Ciphertext = (Message^e) % n
    encrypted_msg = pow(message, e, n)

    # 5. Decryption: Plaintext = (Ciphertext^d) % n
    decrypted_msg = pow(encrypted_msg, d, n)

    return n, e, d, encrypted_msg, decrypted_msg

# Example usage with small primes for demonstration
p_prime = 61
q_prime = 53
msg = 42

n, e, d, cipher, plain = rsa_program(p_prime, q_prime, msg)

print(f"Public Key (e, n): ({e}, {n})")
print(f"Private Key (d, n): ({d}, {n})")
print(f"Original Message: {msg}")
print(f"Encrypted Message: {cipher}")
print(f"Decrypted Message: {plain}")
