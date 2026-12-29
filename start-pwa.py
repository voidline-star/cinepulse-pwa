"""启动本地 PWA 预览服务（仅 Python 标准库，无第三方依赖）。"""
import functools
import http.server
import mimetypes
import socket
import sys
from pathlib import Path

mimetypes.add_type("application/manifest+json", ".webmanifest")

root = Path(__file__).parent.resolve()
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root))
server = http.server.ThreadingHTTPServer(("0.0.0.0", port), handler)

try:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    lan_ip = s.getsockname()[0]
    s.close()
except Exception:
    lan_ip = "你的电脑局域网IP"

print(f"影脉 CinePulse PWA 本地服务已启动：")
print(f"  本机预览：http://localhost:{port}/")
print(f"  局域网地址：http://{lan_ip}:{port}/ （注：手机安装 PWA 需 HTTPS 部署，如 GitHub Pages / Cloudflare Pages / Netlify）")
print("按 Ctrl+C 停止服务。")
try:
    server.serve_forever()
except KeyboardInterrupt:
    pass
