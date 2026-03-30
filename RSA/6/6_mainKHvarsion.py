import tkinter as tk
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64, os

if not os.path.exists('priv.pem'):
    k = RSA.generate(2048)
    open('priv.pem','wb').write(k.export_key('PEM'))
    open('pub.pem','wb').write(k.publickey().export_key('PEM'))

priv = open('priv.pem','rb').read()
pub  = open('pub.pem','rb').read()

def encrypt_num(n):
    c = PKCS1_v1_5.new(RSA.import_key(pub))
    return base64.b64encode(c.encrypt(str(n).encode())).decode()

def decrypt_num(cipher_b64):
    c = PKCS1_v1_5.new(RSA.import_key(priv))
    return int(c.decrypt(base64.b64decode(cipher_b64), b'').decode())

def enc():
    res = encrypt_num(int(ent.get()))
    ent.delete(0, tk.END); ent.insert(0, res)

def dec():
    res = decrypt_num(ent.get())
    ent.delete(0, tk.END); ent.insert(0, res)

root = tk.Tk()
tk.Label(root, text='Число:').pack()
ent = tk.Entry(root, width=60)
ent.pack(padx=10)
tk.Button(root, text='Зашифровать', command=enc).pack(pady=2)
tk.Button(root, text='Расшифровать', command=dec).pack(pady=2)
root.mainloop()