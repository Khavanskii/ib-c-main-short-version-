# Разработать консольное приложение для генерации ключей.
from Crypto.PublicKey import RSA

key = RSA.generate(2048)
with open('priv.pem', 'wb') as f:
    f.write(key.export_key('PEM'))
with open('pub.pem', 'wb') as f:
    f.write(key.publickey().export_key('PEM'))
print('Ключи сохранены: priv.pem, pub.pem')