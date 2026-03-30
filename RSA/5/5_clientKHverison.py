import socket, base64, os
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5

sock = socket.socket()
sock.connect(('localhost', 8888))

pub = sock.recv(2048)
msg = input('Введите сообщение: ').encode()

c = PKCS1_v1_5.new(RSA.import_key(pub))
enc = b''.join(c.encrypt(msg[i:i+200]) for i in range(0,len(msg),200))
sock.send(base64.b64encode(enc))
sock.close()
print('Отправлено!')