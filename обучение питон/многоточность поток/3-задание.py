import threading
import time


class WorkerThread(threading.Thread):

    def __init__(self, name, work_time):
        super().__init__()
        self.worker_name = name
        self.work_time = work_time

    def run(self):
        print("------------")
        print("Имя потока:", self.name)
        print("ID потока:", threading.get_ident())
        print("Работает:", self.is_alive())

        print(self.worker_name, "начал работу")

        time.sleep(self.work_time)

        print(self.worker_name, "завершил работу")
        print("Работает:", self.is_alive())


workers = [
    WorkerThread("Работник 1", 2),
    WorkerThread("Работник 2", 3),
    WorkerThread("Работник 3", 1),
    WorkerThread("Работник 4", 2)
]

for worker in workers:
    worker.start()

for worker in workers:
    worker.join()

print("\nПосле завершения всех потоков:")

for worker in workers:
    print(worker.name, "-", worker.is_alive())

    #Поток сначала создается, затем запускается с помощью метода start()
    #Во время выполнения метод is_alive() возвращает True.
    #После завершения работы и выполнения метода join() поток перестает работать, поэтому is_alive() становится False.
    #Каждый поток имеет свое имя (name) и собственный идентификатор (ident).