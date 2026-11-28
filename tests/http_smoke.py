"""Serve the generated build on loopback and verify every page and asset."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote
from urllib.request import ProxyHandler, build_opener
import threading

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
OPENER = build_opener(ProxyHandler({}))


class QuietHandler(SimpleHTTPRequestHandler):
    """Suppress per-request access logging during smoke tests."""

    def log_message(self, *args):
        pass


def main():
    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(DIST)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    count = 0
    try:
        for file_path in sorted(DIST.rglob('*')):
            if not file_path.is_file():
                continue
            rel = file_path.relative_to(DIST).as_posix()
            url = f'http://127.0.0.1:{server.server_port}/' + quote(rel)
            with OPENER.open(url, timeout=5) as response:
                assert response.status == 200 and response.read() == file_path.read_bytes(), rel
            count += 1

        for index_file in DIST.rglob('index.html'):
            rel = index_file.parent.relative_to(DIST).as_posix()
            url = f'http://127.0.0.1:{server.server_port}/' + ('' if rel == '.' else quote(rel) + '/')
            with OPENER.open(url, timeout=5) as response:
                assert response.status == 200 and response.read() == index_file.read_bytes(), rel
            count += 1
    finally:
        server.shutdown()
        server.server_close()
        thread.join()

    print(f'{count} HTTP smoke checks passed; exact served bytes matched.')


if __name__ == '__main__':
    main()
