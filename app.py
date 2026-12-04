from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


if __name__ == "__main__":
    with ThreadingHTTPServer(("0.0.0.0", 8000), SimpleHTTPRequestHandler) as server:
        server.serve_forever()
