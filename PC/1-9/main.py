import hashlib, subprocess, uuid, platform, os, wmi

def get_hash(*parts): return hashlib.sha256('|'.join(str(p) for p in parts).encode()).hexdigest()
def mac(): return str(uuid.getnode())
def disk_serial():
    try:
        r = subprocess.run('wmic diskdrive get serialnumber', shell=True, capture_output=True, text=True)
        sn = r.stdout.strip().split('\n')[1].strip()
        return sn if sn else '0'
    except: return '0'
def cpu_freq():
    try:
        return str(int(wmi.WMI().Win32_Processor()[0].MaxClockSpeed or 0))
    except: return '0'
def username(): return os.getenv('USERNAME') or 'unknown'
def os_version(): return platform.version()
def hostname(): return platform.node()
def bios_serial():
    try:
        r = subprocess.run('wmic bios get serialnumber', shell=True, capture_output=True, text=True)
        sn = r.stdout.strip().split('\n')[1].strip()
        return sn if sn else '0'
    except: return '0'
def check_license(h):
    try:
        with open('license.dat', 'r') as f: lic = f.read().strip()
    except:
        with open('license.dat', 'w') as f: f.write(h)
        print("Лицензия создана. Перезапустите программу.")
        exit(1)
    if lic != h: exit(1)
    print("OK — доступ разрешён.")
variants = {
    1: lambda: (disk_serial(), mac()), # 1. Серийный номер раздела жесткого диска, MAC-адрес сетевой карты
    2: lambda: (username(), cpu_freq()), # 2. Информация из реестра, тактовая частота процессора
    3: lambda: (os_version(), mac()), # 3. Версия операционной системы, MAC-адрес сетевой карты
    4: lambda: (username(), disk_serial()), # 4. Имя пользователя, серийный номер раздела жесткого диска
    5: lambda: (hostname(), username()), # 5. Название компьютера, информация из реестра
    6: lambda: (bios_serial(), username()), # 6. Версия БИОС, имя пользователя
    7: lambda: (disk_serial(), username()), # 7. Серийный номер раздела жесткого диска, имя пользователя
    8: lambda: (username(), cpu_freq()), # 8. Имя пользователя, тактовая частота процессора
    9: lambda: (mac(), cpu_freq()), # 9. MAC-адрес сетевой карты, тактовая частота процессора
}
print("Выберите вариант (1-9):")
choice = int(input())
if choice in variants:
    param1, param2 = variants[choice]()
    print(f"Параметры: {param1}, {param2}")
    h = get_hash(param1, param2)
    check_license(h)
else:
    print("Неверный вариант")