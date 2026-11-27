import http.server
import socketserver
import threading
import webbrowser
from pathlib import Path


HOST = "127.0.0.1"
PORT = 8080
ROOT = Path(__file__).resolve().parent


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def open_browser():
    webbrowser.open(f"http://{HOST}:{PORT}/index.html")


if __name__ == "__main__":
    handler = lambda *args, **kwargs: http.server.SimpleHTTPRequestHandler(
        *args, directory=str(ROOT), **kwargs
    )
    with ReusableTCPServer((HOST, PORT), handler) as server:
        print("太极安全卫士已启动")
        print(f"访问地址：http://{HOST}:{PORT}/index.html")
        print("关闭此窗口即可停止服务")
        threading.Timer(0.8, open_browser).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\n服务已停止")
