from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import mimetypes
import os


BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class MyHandler(BaseHTTPRequestHandler):

    def send_html(self, content, status_code=200):
        self.send_response(status_code)

        self.send_header(
            "Content-Type",
            "text/html; charset=utf-8"
        )

        self.send_header(
            "X-Powered-By",
            "Python"
        )

        self.end_headers()

        self.wfile.write(
            content.encode("utf-8")
        )

    def send_file(self, file_path):

        if not os.path.isfile(file_path):
            self.send_html(
                """
                <!DOCTYPE html>
                <html lang="ru">
                <head>
                    <meta charset="UTF-8">
                    <title>404</title>
                </head>
                <body>
                    <h1>404</h1>
                    <p>File Not Found</p>
                    <a href="/">Вернуться на главную</a>
                </body>
                </html>
                """,
                404
            )
            return

        mime_type, _ = mimetypes.guess_type(file_path)

        if mime_type is None:
            mime_type = "application/octet-stream"

        with open(file_path, "rb") as file:
            content = file.read()

        self.send_response(200)

        self.send_header(
            "Content-Type",
            mime_type
        )

        self.send_header(
            "X-Powered-By",
            "Python"
        )

        self.end_headers()

        self.wfile.write(content)

    def do_GET(self):

        print(self.command, self.path)

        parsed_url = urlparse(self.path)
        path = parsed_url.path

        # Главная страница
        if path == "/":
            file_path = os.path.join(
                BASE_DIR,
                "pages",
                "index.html"
            )

            self.send_file(file_path)

        # Страница "О нас"
        elif path == "/about":
            file_path = os.path.join(
                BASE_DIR,
                "pages",
                "about.html"
            )

            self.send_file(file_path)

        # Страница контактов
        elif path == "/contact":
            file_path = os.path.join(
                BASE_DIR,
                "pages",
                "contact.html"
            )

            self.send_file(file_path)

        # Приветствие с параметром name
        elif path == "/greet":

            query = parse_qs(parsed_url.query)

            name = query.get("name")

            if not name:
                self.send_html(
                    """
                    <h1>400 Bad Request</h1>
                    <p>Parameter "name" is required</p>
                    """,
                    400
                )
                return

            name = name[0]

            self.send_html(
                f"""
                <h1>Привет, {name}!</h1>
                <a href="/">Вернуться на главную</a>
                """
            )

        # Получение файлов
        elif path.startswith("/files/"):

            filename = path[len("/files/"):]

            file_path = os.path.abspath(
                os.path.join(
                    BASE_DIR,
                    "files",
                    filename
                )
            )

            files_dir = os.path.abspath(
                os.path.join(BASE_DIR, "files")
            )

            # Защита от выхода из папки files
            if not file_path.startswith(
                files_dir + os.sep
            ):
                self.send_html(
                    """
                    <h1>403 Forbidden</h1>
                    <p>Доступ запрещён.</p>
                    """,
                    403
                )
                return

            self.send_file(file_path)

        # Любой неизвестный маршрут
        else:
            self.send_html(
                """
                <!DOCTYPE html>
                <html lang="ru">

                <head>
                    <meta charset="UTF-8">
                    <title>404</title>
                </head>

                <body>

                    <h1>404</h1>

                    <p>Страница не найдена</p>

                    <a href="/">
                        Вернуться на главную
                    </a>

                </body>

                </html>
                """,
                404
            )


server = HTTPServer(
    ("localhost", 8000),
    MyHandler
)

print("Сервер запущен!")
print("http://localhost:8000")

server.serve_forever()