import http.server
import socketserver
from pathlib import Path

PORT = 8000
ROOT_DIR = Path(__file__).resolve().parent

class MedicationReminderHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT_DIR), **kwargs)

    def log_message(self, format, *args):
        # Keep logs minimal for local use.
        print(format % args)


def run_server():
    with socketserver.TCPServer(("", PORT), MedicationReminderHandler) as httpd:
        print(f"Serving Medication Reminder app at http://127.0.0.1:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    run_server()
