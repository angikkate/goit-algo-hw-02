#Завдання 1. Імітація роботи сервісного центру (черга заявок)

from queue import Queue
import time

# створюємо чергу заявок
queue = Queue()
request_id = 1

def generate_request():
    """Генерує нову заявку та додає її до черги"""
    global request_id
    request = f"Request-{request_id}"
    queue.put(request)
    print(f"Згенеровано: {request}")
    request_id += 1

def process_request():
    """Обробляє заявку з черги"""
    if not queue.empty():
        request = queue.get()
        print(f"Обробляється: {request}")
    else:
        print("Черга пуста, немає заявок для обробки.")

# головний цикл програми (імітація)
for _ in range(5):  # наприклад, 5 ітерацій
    generate_request()
    time.sleep(1)  # пауза, щоб показати послідовність
    process_request()
    time.sleep(1)
