import socket, os, base64
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5

if not os.path.exists('priv.pem'):
    k = RSA.generate(2048)
    open('priv.pem','wb').write(k.export_key('PEM'))
    open('pub.pem','wb').write(k.publickey().export_key('PEM'))

priv = open('priv.pem','rb').read()
pub  = open('pub.pem','rb').read()

srv = socket.socket()
srv.bind(('localhost', 9999))
srv.listen(1)
print('Ожидание подключения...')
conn, _ = srv.accept()

conn.send(pub)
enc = base64.b64decode(conn.recv(65536))
conn.close()

c = PKCS1_v1_5.new(RSA.import_key(priv))
dec = b''.join(c.decrypt(enc[i:i+256], b'') for i in range(0,len(enc),256))
open('received_file.bin','wb').write(dec)
print('Файл получен и расшифрован!')