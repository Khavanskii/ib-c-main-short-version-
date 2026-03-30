# Реализовать программу для шифрования / дешифрования текстов, работающую по алгоритму RSA. Программа должна уметь работать с текстом произвольной длины.
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64
import os

def gen_keys():
    key = RSA.generate(2048)
    with open('priv.pem', 'wb') as f:
        f.write(key.export_key('PEM'))
    with open('pub.pem', 'wb') as f:
        f.write(key.publickey().export_key('PEM'))

def load_keys():
    with open('priv.pem', 'rb') as f:
        priv = f.read()
    with open('pub.pem', 'rb') as f:
        pub = f.read()
    return priv, pub

def encrypt_text(text, pub):
    data = text.encode()
    key = RSA.import_key(pub)
    c = PKCS1_v1_5.new(key)
    enc = b''
    for i in range(0, len(data), 200):
        enc += c.encrypt(data[i:i+200])
    return base64.b64encode(enc).decode()

def decrypt_text(cipher_b64, priv):
    enc = base64.b64decode(cipher_b64)
    key = RSA.import_key(priv)
    c = PKCS1_v1_5.new(key)
    dec = b''
    for i in range(0, len(enc), 256):
        dec += c.decrypt(enc[i:i+256], b'')
    return dec.decode(errors='replace')

if not os.path.exists('priv.pem'):
    gen_keys()

priv, pub = load_keys()

text = input('Введите текст: ')
mode = input('e/d? ')
if mode == 'e':
    res = encrypt_text(text, pub)
    print('Шифр:', res)
else:
    cipher = input('Вставьте шифр: ')
    res = decrypt_text(cipher, priv)
    print('Расшифровка:', res)