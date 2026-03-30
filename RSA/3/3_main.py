# 3 Разработать визуальное приложение для шифрования/дешифрования произвольных файлов.
import tkinter as tk
from tkinter import filedialog, messagebox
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

def encrypt(data, pub):
    key = RSA.import_key(pub)
    c = PKCS1_v1_5.new(key)
    enc = b''
    for i in range(0, len(data), 200):
        enc += c.encrypt(data[i:i+200])
    return base64.b64encode(enc).decode()

def decrypt(cipher_b64, priv):
    key = RSA.import_key(priv)
    c = PKCS1_v1_5.new(key)
    enc = base64.b64decode(cipher_b64)
    dec = b''
    for i in range(0, len(enc), 256):
        dec += c.decrypt(enc[i:i+256], b'')
    return dec

if not os.path.exists('priv.pem'):
    gen_keys()

priv, pub = load_keys()

def do(mode):
    path = filedialog.askopenfilename()
    if not path: return
    with open(path, 'rb') as f:
        data = f.read()
    if mode == 'e':
        cipher = encrypt(data, pub)
        with open(path + '.enc', 'w') as f:
            f.write(cipher)
        messagebox.showinfo('OK', 'Зашифровано')
    else:
        with open(path, 'r') as f:
            cipher = f.read()
        plain = decrypt(cipher, priv)
        with open(path + '.dec', 'wb') as f:
            f.write(plain)
        messagebox.showinfo('OK', 'Расшифровано')

root = tk.Tk()
tk.Button(root, text='Шифр', command=lambda: do('e')).pack()
tk.Button(root, text='Дешифр', command=lambda: do('d')).pack()
root.mainloop()