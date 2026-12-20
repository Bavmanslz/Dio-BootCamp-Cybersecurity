"""Laboratório local para estudar SQL Injection em um login.

Execute com: python lab/app.py
O servidor escuta somente em 127.0.0.1 e usa um banco SQLite em memória.
"""

from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from sqlite3 import Connection, Error, connect
from urllib.parse import parse_qs

HOST = "127.0.0.1"
PORT = 8000
MAX_REQUEST_BYTES = 4096


def create_database() -> Connection:
    """Cria e popula um banco temporário com contas fictícias."""
    database = connect(":memory:")
    database.execute(
        "CREATE TABLE users (username TEXT PRIMARY KEY, password TEXT NOT NULL)"
    )
    database.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        [("aluna", "dio123"), ("mentor", "trilha456")],
    )
    return database


def authenticate(database: Connection, username: str, password: str) -> str | None:
    """Autentica usando parâmetros para tratar entradas como dados."""
    query = "SELECT username FROM users WHERE username = ? AND password = ?"
    row = database.execute(query, (username, password)).fetchone()
    return row[0] if row else None


def render_page(message: str = "") -> str:
    safe_message = escape(message)
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Laboratório de SQL Injection</title>
</head>
<body>
  <h1>Login — laboratório local</h1>
  <p>Exemplo didático de login protegido contra SQL Injection por consulta parametrizada.</p>
  <p>Contas fictícias para teste normal: <code>aluna / dio123</code> e
  <code>mentor / trilha456</code>. Os dados são recriados a cada execução.</p>
  <form method="post" action="/login">
    <label>Usuário <input name="username" autocomplete="username" required></label>
    <label>Senha <input name="password" type="password"
      autocomplete="current-password" required></label>
    <button type="submit">Entrar</button>
  </form>
  <p role="status">{safe_message}</p>
</body>
</html>"""


class LoginHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self._send_page()

    def do_POST(self) -> None:
        if self.path != "/login":
            self.send_error(404)
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_error(400, "Content-Length inválido")
            return

        if content_length < 0 or content_length > MAX_REQUEST_BYTES:
            self.send_error(413, "Formulário muito grande")
            return

        form_data = self.rfile.read(content_length).decode("utf-8", errors="replace")
        try:
            fields = parse_qs(form_data, keep_blank_values=True, max_num_fields=10)
        except ValueError:
            self.send_error(400, "Formulário inválido")
            return

        username = fields.get("username", [""])[0]
        password = fields.get("password", [""])[0]
        try:
            logged_in_user = authenticate(self.server.database, username, password)
        except Error:
            self._send_page("A consulta SQL falhou; tente outra entrada.", status=400)
            return

        if logged_in_user:
            self._send_page(f"Login demonstrativo bem-sucedido para {logged_in_user}.")
        else:
            self._send_page("Usuário ou senha inválidos.", status=401)

    def _send_page(self, message: str = "", status: int = 200) -> None:
        body = render_page(message).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


class LocalLoginServer(HTTPServer):
    def __init__(self, database: Connection) -> None:
        super().__init__((HOST, PORT), LoginHandler)
        self.database = database


def main() -> None:
    database = create_database()
    try:
        with LocalLoginServer(database) as server:
            print(f"Laboratório disponível somente neste computador: http://{HOST}:{PORT}")
            server.serve_forever()
    except OSError as error:
        print(f"Não foi possível iniciar o servidor local: {error}")
    finally:
        database.close()


if __name__ == "__main__":
    main()
