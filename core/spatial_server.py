import http.server
import socketserver
import threading
import os

PORT = 8080
DIRECTORY = os.path.join(os.path.dirname(os.path.dirname(__file__)), "spatial")

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

def start_spatial_server():
    """Starts a non-blocking background server for the Spatial OS web stack."""
    def run():
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            httpd.serve_forever()

    server_thread = threading.Thread(target=run, daemon=True)
    server_thread.start()