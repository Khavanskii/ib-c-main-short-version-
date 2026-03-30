import os
import socket, base64
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5

if not os.path.exists('send_file.bin'):
    print('Файл send_file.bin не найден'); exit(1)

sock = socket.socket()
sock.connect(('localhost', 9999))

pub = sock.recv(2048)
data = open('send_file.bin','rb').read()

c = PKCS1_v1_5.new(RSA.import_key(pub))
enc = b''.join(c.encrypt(data[i:i+200]) for i in range(0,len(data),200))
sock.send(base64.b64encode(enc))
sock.close()
print('Файл отправлен и зашифрован!')