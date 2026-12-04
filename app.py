from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


def create_server(address):
    return ThreadingHTTPServer(address, SimpleHTTPRequestHandler)


if __name__ == "__main__":
    with create_server(("0.0.0.0", 8000)) as server:
        server.serve_forever()
