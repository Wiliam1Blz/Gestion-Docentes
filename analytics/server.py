"""API opcional de análisis descriptivo. Ejecutar: python server.py"""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from analisis import analizar


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            return self.send_json(200, {"ok": True, "servicio": "analisis-docente"})
        return self.send_json(404, {"error": "Ruta no encontrada"})

    def do_POST(self):
        if self.path != "/analizar":
            return self.send_json(404, {"error": "Ruta no encontrada"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size < 1 or size > 1_000_000:
                return self.send_json(413, {"error": "El cuerpo debe tener entre 1 byte y 1 MB"})
            payload = json.loads(self.rfile.read(size))
            return self.send_json(200, analizar(payload))
        except (ValueError, json.JSONDecodeError) as exc:
            return self.send_json(400, {"error": str(exc)})

    def log_message(self, fmt, *args):
        print("[analisis] " + fmt % args)


if __name__ == "__main__":
    host = os.getenv("INTELIGENCIA_HOST", "127.0.0.1")
    port = int(os.getenv("INTELIGENCIA_PORT", "8010"))
    print(f"Servicio de análisis disponible en http://{host}:{port}")
    HTTPServer((host, port), Handler).serve_forever()
