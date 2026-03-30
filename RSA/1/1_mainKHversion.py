# Лабораторная работа №3 — RSA шифрование/дешифрование файлов
# pip install pycryptodome

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64, sys, os

def gen_keys():
    key = RSA.generate(2048)
    open('priv.pem', 'wb').write(key.export_key())
    open('pub.pem',  'wb').write(key.publickey().export_key())
    print("Ключи сгенерированы: priv.pem, pub.pem")

def encrypt_file(path):
    cipher = PKCS1_v1_5.new(RSA.import_key(open('pub.pem').read()))
    data = open(path, 'rb').read()
    enc = b''.join(cipher.encrypt(data[i:i+200]) for i in range(0, len(data), 200))
    open(path + '.enc', 'wb').write(base64.b64encode(enc))
    print(f"Зашифровано -> {path}.enc")

def decrypt_file(path):
    cipher = PKCS1_v1_5.new(RSA.import_key(open('priv.pem').read()))
    enc = base64.b64decode(open(path, 'rb').read())
    dec = b''.join(cipher.decrypt(enc[i:i+256], b'') for i in range(0, len(enc), 256))
    open(path + '.dec', 'wb').write(dec)
    print(f"Расшифровано -> {path}.dec")

# --- Точка входа ---
if not os.path.exists('priv.pem'):
    gen_keys()

path = input("Путь к файлу: ").strip()
mode = input("Режим (e — шифровать, d — расшифровать): ").strip()

if mode == 'e':
    encrypt_file(path)
elif mode == 'd':
    decrypt_file(path)
else:
    print("Неверный режим. Используйте e или d.")