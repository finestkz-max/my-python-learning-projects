from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime


class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/":
            self.send_response(200)
            content = """
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Главная</title>
            </head>
            <body>
                <h1>Главная страница</h1>
                <p>Добро пожаловать на мой сайт!</p>
            </body>
            </html>
            """

        elif self.path == "/about":
            self.send_response(200)
            content = """
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Обо мне</title>
            </head>
            <body>
                <h1>О разработчике</h1>
                <p>Этот сайт создан в рамках практической работы по Python.</p>
            </body>
            </html>
            """

        elif self.path == "/courses":
            self.send_response(200)
            content = """
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Курсы</title>
            </head>
            <body>
                <h1>Список курсов</h1>
                <ul>
                    <li>Python</li>
                    <li>HTML и CSS</li>
                    <li>Web-разработка</li>
                </ul>
            </body>
            </html>
            """

        elif self.path == "/contacts":
            self.send_response(200)
            content = """
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Контакты</title>
            </head>
            <body>
                <h1>Контакты</h1>
                <p>Email: student@example.com</p>
            </body>
            </html>
            """

        elif self.path == "/time":
            self.send_response(200)
            current_time = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
            content = f"""
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Время</title>
            </head>
            <body>
                <h1>Текущее время</h1>
                <p>{current_time}</p>
            </body>
            </html>
            """

        else:
            self.send_response(404)
            content = """
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Ошибка</title>
            </head>
            <body>
                <h1>Ошибка 404</h1>
                <p>Страница не найдена.</p>
            </body>
            </html>
            """

        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()

        self.wfile.write(content.encode("utf-8"))


server = HTTPServer(("localhost", 8000), MyHandler)

print("Сервер запущен!")
print("Откройте: http://localhost:8000")

server.serve_forever()