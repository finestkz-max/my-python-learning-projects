import threading
import time

exam = threading.Event()


def student(name):
    print(f"{name} ждёт начала экзамена.")
    exam.wait()
    print(f"{name} начал выполнять задание.")


threads = []

for i in range(1, 6):
    t = threading.Thread(target=student, args=(f"Студент {i}",))
    threads.append(t)
    t.start()

print("Подготовка к экзамену...")
time.sleep(5)

print("Экзамен начался!")
exam.set()

for t in threads:
    t.join()