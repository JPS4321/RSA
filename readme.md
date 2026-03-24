
# Proyecto RSA

## 1. Descripción del proyecto

Este proyecto implementa distintos mecanismos criptográficos modernos utilizados en sistemas reales para garantizar confidencialidad, integridad y autenticidad de la información.

Se desarrollan cuatro componentes principales:

1. **Generación de claves RSA**
2. **Cifrado y descifrado con RSA-OAEP**
3. **Cifrado híbrido (RSA + AES-GCM)**
4. **Análisis de propiedades criptográficas (OAEP y estructura PEM)**

El objetivo es comprender por qué en sistemas reales no se usa RSA directamente para cifrar datos grandes, sino en combinación con algoritmos simétricos como AES.

---

## 2. Instalación

### Requisitos
- Python 3.x
- Librerías necesarias:

```bash
pip install pycryptodome
````

---

## 3. Uso

###  1. Generación de claves RSA

```bash
python generar_claves.py
```

Genera:

* `private_key.pem` (protegida con passphrase)
* `public_key.pem`

---

###  2. Cifrado y descifrado con RSA-OAEP

```bash
python rsa_oaep.py
```

* Cifra un mensaje
* Lo descifra
* Demuestra que el cifrado no es determinista

---

###  3. Cifrado híbrido RSA + AES-GCM

```bash
python hybrid_crypto.py
```

* Cifra documentos pequeños y grandes
* Usa:

  * AES-256-GCM → cifrado de datos
  * RSA-OAEP → cifrado de clave

---

## 4. Ejemplos de ejecución

### RSA-OAEP

```
¿Son iguales los cifrados? False
Descifrado: Mensaje secreto MediSoft
```

---

### Cifrado híbrido

```
Original: b'Contrato de confidencialidad...'
Descifrado: b'Contrato de confidencialidad...'
Archivo 1 MB: OK
```

---

## 5. Respuestas teóricas

### ¿Por qué no cifrar directamente con RSA?

RSA no se utiliza para cifrar documentos directamente porque:

* Tiene limitaciones de tamaño (no soporta archivos grandes)
* Es computacionalmente costoso
* No es eficiente para grandes volúmenes de datos

Por ello se utiliza un esquema híbrido:

* AES cifra el documento
* RSA protege la clave AES

---

### ¿Por qué cifrar el mismo mensaje dos veces produce resultados distintos?

Esto ocurre debido a que RSA-OAEP incorpora aleatoriedad en el proceso de cifrado mediante un padding aleatorio. Cada vez que se cifra el mismo mensaje, se genera un valor aleatorio diferente, lo que produce un ciphertext distinto.

Esto demuestra la propiedad de seguridad semántica, la cual evita que un atacante pueda identificar si dos mensajes cifrados son iguales.

---

### ¿Qué contiene un archivo .pem?

Un archivo `.pem` contiene datos criptográficos codificados en Base64, delimitados por encabezados y pies de página.

Ejemplo:

```
-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8A...
-----END PUBLIC KEY-----
```

Estructura:

* Encabezado (BEGIN)
* Contenido codificado en Base64
* Pie de cierre (END)

Internamente, el contenido representa estructuras binarias (ASN.1/DER) que incluyen:

* Clave pública: módulo (n) y exponente (e)
* Clave privada: incluye además exponentes privados y parámetros CRT

---
