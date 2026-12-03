from http.server import HTTPServer, BaseHTTPRequestHandler


class MyHandler(BaseHTTPRequestHandler):

    def send_page(self, title, content, status_code=200):
        html = f"""
        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <title>{title}</title>
        </head>

        <body>

            <h1>{title}</h1>

            {content}

            <hr>

            <nav>
                <a href="/">Главная</a> |
                <a href="/about">Обо мне</a> |
                <a href="/projects">Проекты</a> |
                <a href="/skills">Навыки</a> |
                <a href="/contacts">Контакты</a> |
                <a href="/status">Статус сервера</a>
            </nav>

        </body>
        </html>
        """

        self.send_response(status_code)
        self.send_header(
            "Content-Type",
            "text/html; charset=utf-8"
        )
        self.end_headers()

        self.wfile.write(html.encode("utf-8"))

    def do_GET(self):

        if self.path == "/":
            self.send_page(
                "Главная страница",
                """
                <p>Добро пожаловать на мой персональный сайт!</p>
                <p>Я изучаю Python и веб-разработку.</p>
                """
            )

        elif self.path == "/about":
            self.send_page(
                "Обо мне",
                """
                <p>Меня зовут Айжан.</p>
                <p>Я изучаю Python, веб-разработку и тестирование.</p>
                """
            )

        elif self.path == "/projects":
            self.send_page(
                "Мои проекты",
                """
                <h2>Проекты</h2>
                <ul>
                    <li>Мини-сайт на Python</li>
                    <li>Статический веб-сервер</li>
                    <li>Учебные проекты</li>
                </ul>
                """
            )

        elif self.path == "/skills":
            self.send_page(
                "Мои навыки",
                """
                <h2>Навыки</h2>
                <ul>
                    <li>Python</li>
                    <li>HTML</li>
                    <li>CSS</li>
                    <li>JavaScript</li>
                    <li>Тестирование</li>
                </ul>
                """
            )

        elif self.path == "/contacts":
            self.send_page(
                "Контакты",
                """
                <p>Email: student@example.com</p>
                <p>Телефон: +7 700 000 00 00</p>
                """
            )

        elif self.path == "/status":
            self.send_page(
                "Статус сервера",
                """
                <p>Server: ONLINE</p>
                <p>Port: 8000</p>
                <p>Status: 200</p>
                """
            )

        elif self.path == "/not-found":
            self.send_page(
                "Ошибка 404",
                """
                <p>Это демонстрационная страница ошибки 404.</p>
                <p>Страница не найдена.</p>
                """,
                404
            )

        else:
            self.send_page(
                "Ошибка 404",
                """
                <p>Такой страницы не существует.</p>
                """,
                404
            )


server = HTTPServer(("localhost", 8000), MyHandler)

print("Сервер запущен!")
print("Откройте http://localhost:8000")

server.serve_forever()