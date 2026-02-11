import http.server as hs
import logging
import os
import subprocess
import sys

from urllib.parse import parse_qs, urlsplit

DEFAULT_FILE = "index.html"
REDIRECT_FILE = "redirect.html"

logger = logging.getLogger(__file__)
logger.addHandler(logging.StreamHandler(sys.stdout))
logger.setLevel(logging.INFO)


class web_handler(hs.BaseHTTPRequestHandler):
    def load_file(self, file):
        if not os.path.isfile(file):
            return 404, "404".encode("utf-8")
        else:
            with open(file, 'rb') as fh:
                return 200, fh.read()

    def get_file_type(self, file):
        type_by_extension = {
            "html": "text/html",
            "css": "text/css",
            "js": "application/javascript",
        }
        extension = file.split(".")[-1]
        return type_by_extension.get(extension, "text/html")
    
    def send_the_response(self, status_code, content_type, contests):
        self.send_response(status_code)
        self.send_header("Content-type", content_type)
        self.end_headers()
        self.wfile.write(contests)

    def do_GET(self):
        logger.info(f"Received GET request for path: {self.path}")
        file = f"/{DEFAULT_FILE}"
        status_code, file_contents = self.load_file(f"{os.path.curdir}{file}")
        file_type = self.get_file_type(file)
        self.send_the_response(status_code, file_type, file_contents)

    def do_POST(self):
        logger.info(dir(self.request))
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = parse_qs(self.rfile.read(content_length).decode())
        logger.info(f"Received POST data: {post_data}")
        try:
            url = urlsplit(post_data.get("url", [None])[0])
            query_params = parse_qs(url.query)
            new_url = f"{url.scheme}://{url.netloc}{url.path}?v={query_params.get('v', [None])[0]}"
            logger.info(f"Parsed URL: {post_data.get('url', [None])[0]}")
            subprocess.Popen(["./vid2mp3.sh", new_url])
            self.send_the_response(
                200, "text/html", open(REDIRECT_FILE, "rb").read())
        except Exception as ex:
            logger.exception(ex)
            self.send_the_response(400, "text/plain", "Bad Request".encode())
        

class web_server(hs.HTTPServer):
    def __init__(self, handler, address="0.0.0.0", port=9000):
        super().__init__((address, port), handler)


def main():
    try:
        ws = web_server(web_handler)
        ws.serve_forever()
    except Exception as ex:
        logger.exception(ex)


if __name__ == "__main__":
    main()