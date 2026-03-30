# Разработать клиент-серверное приложение для защищённого обмена сообщениями по сети.
import socket
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64

sock = socket.socket()
sock.connect(('localhost', 8888))

pub = sock.recv(2048)
msg = input('Введите сообщение: ').encode()
key = RSA.import_key(pub)
cipher = PKCS1_v1_5.new(key)
enc = b''
for i in range(0, len(msg), 200):
    enc += cipher.encrypt(msg[i:i+200])
sock.send(base64.b64encode(enc))
sock.close()
print('Отправлено!')