from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

def cifrar_con_rsa(mensaje: bytes, public_key_pem: bytes) -> bytes:
    public_key = RSA.import_key(public_key_pem)
    cipher = PKCS1_OAEP.new(public_key)
    cifrado = cipher.encrypt(mensaje)
    return cifrado

def descifrar_con_rsa(cifrado: bytes, private_key_pem: bytes) -> bytes:
    private_key = RSA.import_key(private_key_pem, passphrase="lab04uvg")
    cipher = PKCS1_OAEP.new(private_key)
    mensaje = cipher.decrypt(cifrado)
    return mensaje


if __name__ == "__main__":
    mensaje = b"Mensaje secreto MediSoft"

    # Leer claves
    with open("public_key.pem", "rb") as f:
        public_key = f.read()

    with open("private_key.pem", "rb") as f:
        private_key = f.read()

    # Cifrar dos veces
    cifrado1 = cifrar_con_rsa(mensaje, public_key)
    cifrado2 = cifrar_con_rsa(mensaje, public_key)

    print("Cifrado 1:", cifrado1.hex())
    print("Cifrado 2:", cifrado2.hex())

    # Descifrar
    descifrado = descifrar_con_rsa(cifrado1, private_key)
    print("Descifrado:", descifrado.decode())

    # Comparación
    print("\n¿Son iguales los cifrados?", cifrado1 == cifrado2)