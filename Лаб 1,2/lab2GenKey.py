import random, math, string

# Вариант 1: P=1e-4, V=15 паролей/мин, T=2 недели
P = 1e-4
V = 15 * 60 * 24 * 14  # переводим в минуты→недели
T = 1

S = math.ceil(V * T / P)  # нижняя граница числа паролей

A = 36  # алфавит: a-z + 0-9
L = math.ceil(math.log(S, A))  # минимальная длина пароля

print(f"S* = {S}, A = {A}, L = {L}")

alphabet = string.ascii_lowercase + string.digits
password = ''.join(random.choice(alphabet) for _ in range(L))
print(f"Пароль: {password}")