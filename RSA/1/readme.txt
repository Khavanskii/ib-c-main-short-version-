Что изменилось:
Убрано:

load_keys() — ключи загружаются напрямую внутри encrypt_file и decrypt_file
sys.argv — убрана поддержка аргументов командной строки, только input()
print("Генерирую ключи...") — убрано сообщение
import sys — больше не нужен

Изменено:

gen_keys() — with open заменены на однострочники
encrypt и decrypt — циклы for с накоплением заменены на join + генератор, убраны промежуточные переменные key, enc, dec
Вместо общих encrypt(data, pub) / decrypt(cipher_b64, priv) — отдельные encrypt_file(path) / decrypt_file(path), каждая сама читает файл и ключ
with open везде заменены на однострочники
Пути ../priv.pem заменены на priv.pem