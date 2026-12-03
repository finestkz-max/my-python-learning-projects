# Исходный и новый файлы
SOURCE = "image.jpg"
COPY = "image_copy.jpg"

# Копирование изображения
with open(SOURCE, "rb") as source_file:
    data = source_file.read()

with open(COPY, "wb") as copy_file:
    copy_file.write(data)

print("Файл успешно скопирован")