# pip install pillow pycryptodome
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import io, base64, os

def gen_keys():
    k = RSA.generate(2048)
    open('priv.pem','wb').write(k.export_key('PEM'))
    open('pub.pem','wb').write(k.publickey().export_key('PEM'))

def load_keys():
    return open('priv.pem','rb').read(), open('pub.pem','rb').read()

def encrypt(data, pub):
    c = PKCS1_v1_5.new(RSA.import_key(pub))
    return base64.b64encode(b''.join(c.encrypt(data[i:i+200]) for i in range(0,len(data),200))).decode()

def decrypt(cipher_b64, priv):
    c = PKCS1_v1_5.new(RSA.import_key(priv))
    enc = base64.b64decode(cipher_b64)
    return b''.join(c.decrypt(enc[i:i+256], b'') for i in range(0,len(enc),256))

def process(mode):
    path = filedialog.askopenfilename()
    if not path: return
    if mode == 'e':
        buf = io.BytesIO()
        Image.open(path).save(buf, 'PNG')
        open(path+'.enc','w').write(encrypt(buf.getvalue(), pub))
        messagebox.showinfo('OK', 'Зашифровано')
    else:
        Image.open(io.BytesIO(decrypt(open(path).read(), priv))).save(path+'.dec.png')
        messagebox.showinfo('OK', 'Расшифровано')

if not os.path.exists('priv.pem'): gen_keys()
priv, pub = load_keys()

root = tk.Tk()
tk.Button(root, text='Шифр изобр.',  command=lambda: process('e')).pack()
tk.Button(root, text='Дешифр изобр.', command=lambda: process('d')).pack()
root.mainloop()