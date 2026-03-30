from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64, os

if not os.path.exists('priv.pem'):
    k = RSA.generate(2048)
    open('priv.pem','wb').write(k.export_key('PEM'))
    open('pub.pem','wb').write(k.publickey().export_key('PEM'))

priv = open('priv.pem','rb').read()
pub  = open('pub.pem','rb').read()

def encrypt_text(text):
    c = PKCS1_v1_5.new(RSA.import_key(pub))
    data = text.encode()
    return base64.b64encode(b''.join(c.encrypt(data[i:i+200]) for i in range(0,len(data),200))).decode()

def decrypt_text(cipher_b64):
    c = PKCS1_v1_5.new(RSA.import_key(priv))
    enc = base64.b64decode(cipher_b64)
    return b''.join(c.decrypt(enc[i:i+256], b'') for i in range(0,len(enc),256)).decode(errors='replace')

mode = input('e/d? ')
if mode == 'e':
    print('Шифр:', encrypt_text(input('Текст: ')))
else:
    print('Расшифровка:', decrypt_text(input('Шифр: ')))