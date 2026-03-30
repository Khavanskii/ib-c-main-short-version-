# Разработать консольное приложение для шифрования/дешифрования произвольных файлов с помощью алгоритма RSA.
# pip install pycryptodome
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64
import sys
import os

def gen_keys():
    key = RSA.generate(2048)
    with open('../priv.pem', 'wb') as f:
        f.write(key.export_key('PEM'))
    with open('../pub.pem', 'wb') as f:
        f.write(key.publickey().export_key('PEM'))

def load_keys():
    with open('../priv.pem', 'rb') as f:
        priv = f.read()
    with open('../pub.pem', 'rb') as f:
        pub = f.read()
    return priv, pub

def encrypt(data, pub):
    key = RSA.import_key(pub)
    cipher = PKCS1_v1_5.new(key)
    enc = b''
    for i in range(0, len(data), 200):
        enc += cipher.encrypt(data[i:i+200])
    return base64.b64encode(enc).decode()

def decrypt(cipher_b64, priv):
    key = RSA.import_key(priv)
    cipher = PKCS1_v1_5.new(key)
    enc = base64.b64decode(cipher_b64)
    dec = b''
    for i in range(0, len(enc), 256):
        dec += cipher.decrypt(enc[i:i+256], b'')
    return dec

if not os.path.exists('../priv.pem'):
    print("Генерирую ключи...")
    gen_keys()

priv, pub = load_keys()

if len(sys.argv) >= 3:
    path = sys.argv[1]
    mode = sys.argv[2]
else:
    path = input("Путь к файлу: ").strip().strip('"\'')
    mode = input("Режим (e/d): ").strip()

with open(path, 'rb') as f:
    data = f.read()

if mode == 'e':
    res = encrypt(data, pub)
    out_path = path + '.enc'
    with open(out_path, 'w') as f:
        f.write(res)
    print(f"Файл зашифрован → {out_path}")
else:
    plain = decrypt(data.decode(), priv)
    out_path = path + '.dec'
    with open(out_path, 'wb') as f:
        f.write(plain)
    print(f"Файл расшифрован → {out_path}")