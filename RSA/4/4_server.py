# 4 Разработать клиент-серверное приложение для защищённой передачи файлов по сети.
import socket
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

if not os.path.exists('priv.pem'):
    gen_keys()

priv, pub = load_keys()

sock = socket.socket()
sock.bind(('localhost', 9999))
sock.listen(1)
conn, addr = sock.accept()

conn.send(pub)  # отправляем публичный ключ
cipher_b64 = conn.recv(65536).decode()
key = RSA.import_key(priv)
cipher = PKCS1_v1_5.new(key)
enc = base64.b64decode(cipher_b64)
dec = b''
for i in range(0, len(enc), 256):
    dec += cipher.decrypt(enc[i:i+256], b'')
with open('received_file.bin', 'wb') as f:
    f.write(dec)
conn.close()
print('Файл получен и расшифрован!')