import threading
import random
import time


files = [
    "photo.jpg",
    "music.mp3",
    "video.mp4",
    "document.pdf",
    "archive.zip"
]


def download(file):
    print(f"Началась загрузка файла {file}")
    time.sleep(random.randint(1, 4))
    print(f"Файл {file} успешно загружен")


threads = []

for file in files:
    t = threading.Thread(target=download, args=(file,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()