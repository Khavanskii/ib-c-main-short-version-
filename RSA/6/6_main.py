# Разработать визуальное приложение для шифрования/дешифрования чисел.
import tkinter as tk
from tkinter import messagebox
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

def encrypt_num(n, pub):
    data = str(n).encode()
    key = RSA.import_key(pub)
    c = PKCS1_v1_5.new(key)
    enc = c.encrypt(data)
    return base64.b64encode(enc).decode()

def decrypt_num(cipher_b64, priv):
    enc = base64.b64decode(cipher_b64)
    key = RSA.import_key(priv)
    c = PKCS1_v1_5.new(key)
    dec = c.decrypt(enc, b'')
    return int(dec.decode())

if not os.path.exists('priv.pem'):
    gen_keys()

priv, pub = load_keys()

root = tk.Tk()
tk.Label(root, text='Число:').pack()
ent = tk.Entry(root)
ent.pack()

def enc():
    n = int(ent.get())
    res = encrypt_num(n, pub)
    ent.delete(0, tk.END)
    ent.insert(0, res)

def dec():
    cipher = ent.get()
    n = decrypt_num(cipher, priv)
    ent.delete(0, tk.END)
    ent.insert(0, n)

tk.Button(root, text='Зашифровать', command=enc).pack()
tk.Button(root, text='Расшифровать', command=dec).pack()
root.mainloop()