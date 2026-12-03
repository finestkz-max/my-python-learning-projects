from http.server import HTTPServer, BaseHTTPRequestHandler
import mimetypes
import os


class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/":
            filename = "index.html"
        else:
            filename = self.path.lstrip("/")

        if os.path.isfile(filename):

            mime_type, _ = mimetypes.guess_type(filename)

            if mime_type is None:
                mime_type = "application/octet-stream"

            try:
                with open(filename, "rb") as file:
                    content = file.read()

                self.send_response(200)
                self.send_header("Content-Type", mime_type)
                self.end_headers()
                self.wfile.write(content)

            except Exception:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(b"500 Internal Server Error")

        else:
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(
                "<h1>404</h1><p>Файл не найден</p>".encode("utf-8")
            )


server = HTTPServer(("localhost", 8000), MyHandler)

print("Сервер запущен!")
print("Откройте http://localhost:8000")

server.serve_forever()