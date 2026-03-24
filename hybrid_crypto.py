import os
from Crypto.PublicKey import RSA
from Crypto.Cipher import AES, PKCS1_OAEP




def encrypt_document(document: bytes, recipient_public_key_pem: bytes) -> bytes:
    
    aes_key = os.urandom(32)

    
    cipher_aes = AES.new(aes_key, AES.MODE_GCM)
    ciphertext, tag = cipher_aes.encrypt_and_digest(document)
    nonce = cipher_aes.nonce

    
    public_key = RSA.import_key(recipient_public_key_pem)
    cipher_rsa = PKCS1_OAEP.new(public_key)
    encrypted_key = cipher_rsa.encrypt(aes_key)

    
    package = (
        len(encrypted_key).to_bytes(2, 'big') +
        encrypted_key +
        nonce +
        tag +
        ciphertext
    )

    return package





def decrypt_document(pkg: bytes, recipient_private_key_pem: bytes) -> bytes:
    
    key_len = int.from_bytes(pkg[:2], 'big')

    
    offset = 2
    encrypted_key = pkg[offset:offset + key_len]
    offset += key_len

    nonce = pkg[offset:offset + 16]
    offset += 16

    tag = pkg[offset:offset + 16]
    offset += 16

    ciphertext = pkg[offset:]

    
    private_key = RSA.import_key(recipient_private_key_pem, passphrase="lab04uvg")
    cipher_rsa = PKCS1_OAEP.new(private_key)
    aes_key = cipher_rsa.decrypt(encrypted_key)

    
    cipher_aes = AES.new(aes_key, AES.MODE_GCM, nonce=nonce)
    document = cipher_aes.decrypt_and_verify(ciphertext, tag)

    return document





if __name__ == "__main__":
    
    with open("public_key.pem", "rb") as f:
        pub = f.read()

    with open("private_key.pem", "rb") as f:
        priv = f.read()

    
    doc = b"Contrato de confidencialidad No. 2025-GT-001"
    pkg = encrypt_document(doc, pub)
    resultado = decrypt_document(pkg, priv)

    print("Original:", doc)
    print("Descifrado:", resultado)

    
    doc_grande = os.urandom(1024 * 1024)
    pkg2 = encrypt_document(doc_grande, pub)

    assert decrypt_document(pkg2, priv) == doc_grande
    print("Archivo 1 MB: OK")