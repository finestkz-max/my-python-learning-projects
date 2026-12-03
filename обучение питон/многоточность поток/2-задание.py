import threading
import time


class WorkerThread(threading.Thread):

    def __init__(self, name, work_time):
        super().__init__()
        self.worker_name = name
        self.work_time = work_time

    def run(self):
        print(f"{self.worker_name} начал работу")

        time.sleep(self.work_time)

        print(f"{self.worker_name} завершил работу")


worker1 = WorkerThread("Работник 1", 2)
worker2 = WorkerThread("Работник 2", 3)
worker3 = WorkerThread("Работник 3", 1)
worker4 = WorkerThread("Работник 4", 2)

worker1.start()
worker2.start()
worker3.start()
worker4.start()

worker1.join()
worker2.join()
worker3.join()
worker4.join()

