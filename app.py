from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"dummy_http_requests_total 1\ndummy_http_errors_count 0\n")

HTTPServer(("0.0.0.0", 9510), Handler).serve_forever()
