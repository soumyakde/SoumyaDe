"""Static file server for the personal page. Same pattern as the Basics4AI site:
a thin wrapper around http.server that adds Cache-Control: no-cache so browsers
revalidate on every use and always pick up updates after a deploy."""
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class NoCacheHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    ThreadingHTTPServer(("0.0.0.0", port), NoCacheHandler).serve_forever()
