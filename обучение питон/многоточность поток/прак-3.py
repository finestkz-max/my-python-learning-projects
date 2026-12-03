import threading
import random

teacher_data = threading.local()


def teacher(num):
    teacher_data.works = random.randint(20, 40)
    print(f"Преподаватель {num} проверил {teacher_data.works} работ.")


threads = []

for i in range(1, 6):
    t = threading.Thread(target=teacher, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

    #Ответ на вопрос
    #Данные одного потока недоступны другим, потому что threading.local() создает
    #отдельное хранилище для каждого потока. Каждый поток работает только со своими данными,
    #поэтому изменения в одном потоке не влияют на остальные.