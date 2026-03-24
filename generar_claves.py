from Crypto.PublicKey import RSA

def generar_par_claves(bits=3072):
    key = RSA.generate(bits)

    private_key = key.export_key(
        format="PEM",
        passphrase="lab04uvg",
        pkcs=8,
        protection="scryptAndAES128-CBC"
    )

    public_key = key.publickey().export_key()

    with open("private_key.pem", "wb") as f:
        f.write(private_key)

    with open("public_key.pem", "wb") as f:
        f.write(public_key)

    print("Claves generadas:")
    print("- private_key.pem (protegida con passphrase)")
    print("- public_key.pem")

if __name__ == "__main__":
    generar_par_claves()