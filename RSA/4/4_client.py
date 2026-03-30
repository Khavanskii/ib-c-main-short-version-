# 4 Разработать клиент-серверное приложение для защищённой передачи файлов по сети.
import socket
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64

sock = socket.socket()
sock.connect(('localhost', 9999))

pub = sock.recv(2048)

# Проверка файла
try:
    with open('send_file.bin', 'rb') as f:
        data = f.read()
except FileNotFoundError:
    print("Файл send_file.bin не найден")
    sock.close()
    exit(1)

key = RSA.import_key(pub)
cipher = PKCS1_v1_5.new(key)
enc = b''
for i in range(0, len(data), 200):
    enc += cipher.encrypt(data[i:i+200])

sock.send(base64.b64encode(enc))
sock.close()
print('Файл отправлен и зашифрован!')