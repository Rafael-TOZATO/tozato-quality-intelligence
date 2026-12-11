import json
import sys
from http.server import BaseHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from agent import answer, get_context_summary, load_knowledge


class handler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.rstrip("/") == "/api/answer":
            try:
                knowledge = load_knowledge()
                self._send(200, {
                    "status": "ok",
                    "application": "TOZATO QUALITY INTELLIGENCE",
                    "summary": get_context_summary(knowledge),
                })
            except Exception:
                self._send(500, {"error": "Não foi possível carregar a base documental."})
            return
        self._send(404, {"error": "Rota não encontrada."})

    def do_POST(self):
        if self.path.rstrip("/") != "/api/answer":
            self._send(404, {"error": "Rota não encontrada."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 12000:
                self._send(400, {"error": "Consulta vazia ou acima do limite permitido."})
                return
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            question = payload.get("question", "")
            if not isinstance(question, str) or len(question) > 2000:
                self._send(400, {"error": "Informe uma consulta textual de até 2.000 caracteres."})
                return
            knowledge = load_knowledge()
            self._send(200, {"answer": answer(question, knowledge)})
        except (json.JSONDecodeError, UnicodeDecodeError):
            self._send(400, {"error": "Corpo da requisição inválido. Envie JSON válido."})
        except Exception:
            self._send(500, {"error": "Falha interna ao consultar a base documental."})

    def log_message(self, format, *args):
        return
