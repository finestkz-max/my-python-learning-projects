from multiprocessing import Process, Queue
import random


def sensor(q):

    for i in range(20):
        temp = random.randint(-20, 40)
        q.put(temp)


if __name__ == "__main__":

    q = Queue()

    processes = []

    for i in range(4):
        p = Process(target=sensor, args=(q,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    temperatures = []

    while not q.empty():
        temperatures.append(q.get())

    print("Минимальная температура:", min(temperatures))
    print("Максимальная температура:", max(temperatures))
    print("Средняя температура:", sum(temperatures) / len(temperatures))

    temperatures.sort()

    print("Все температуры:")
    print(temperatures)