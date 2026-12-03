from http.server import HTTPServer, BaseHTTPRequestHandler
import mimetypes
import os


BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class MyHandler(BaseHTTPRequestHandler):

    def send_file(self, file_path):

        if not os.path.isfile(file_path):
            self.send_error(404, "File Not Found")
            return

        mime_type, _ = mimetypes.guess_type(file_path)

        if mime_type is None:
            mime_type = "application/octet-stream"

        try:
            with open(file_path, "rb") as file:
                content = file.read()

            self.send_response(200)
            self.send_header("Content-Type", mime_type)
            self.end_headers()

            self.wfile.write(content)

        except Exception:
            self.send_error(500, "Internal Server Error")

    def do_GET(self):

        if self.path == "/":
            file_path = os.path.join(
                BASE_DIR,
                "pages",
                "index.html"
            )

        elif self.path == "/about":
            file_path = os.path.join(
                BASE_DIR,
                "pages",
                "about.html"
            )

        elif self.path.startswith("/static/"):
            relative_path = self.path[len("/static/"):]

            file_path = os.path.join(
                BASE_DIR,
                "static",
                relative_path
            )

        elif self.path.startswith("/files/"):
            relative_path = self.path[len("/files/"):]

            file_path = os.path.join(
                BASE_DIR,
                "files",
                relative_path
            )

        else:
            self.send_error(404, "File Not Found")
            return

        self.send_file(file_path)


server = HTTPServer(("localhost", 8000), MyHandler)

print("Сервер запущен!")
print("Откройте http://localhost:8000")

server.serve_forever()