import random

# <- вариант
users = ["Admin", "Ivan", "Sergey", "Boris"]
objects = ["File1", "File2", "Disk", "Folder"]

rights = ["read", "write", "grant"]

matrix = {}
for user in users:
    matrix[user] = {}
    for obj in objects:
        if user == "Admin":
            matrix[user][obj] = rights[:]
        else:
            matrix[user][obj] = [right for right in rights if random.randint(0, 1)]

while True:
    user = input("User: ")
    if user not in users: print("Нет такого"); continue
    print(f"Привет, {user}!")
    for obj in objects:
        print(f"  {obj}: {', '.join(matrix[user][obj]) or 'нет'}")
    while True:
        cmd = input("(read/write/grant/quit): ")
        if cmd == "quit": break
        obj = input("Объект: ")
        if cmd in ("read", "write"):
            print("OK" if obj in objects and cmd in matrix[user][obj] else "Отказ")
        elif cmd == "grant":
            right = input("Право: ")
            target = input("Кому: ")
            if obj in objects and "grant" in matrix[user][obj] and right in matrix[user][
                obj] and target in users and right not in matrix[target][obj]:
                matrix[target][obj].append(right)
                print("Передано")
            else:
                print("Отказ")
