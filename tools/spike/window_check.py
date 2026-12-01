"""Throwaway spike (PLAN 5.1, #83): can a pywebview window carry Dubber on this Windows + Python?

Serves a tiny page, opens it in a WebView2 window, collects what the page can do, writes JSON, closes.
Run twice with the same storage folder: the second run must see the localStorage value from the first.
Usage: python window_check.py <out.json> <storage_dir>
"""
from __future__ import annotations

import ctypes
import http.server
import json
import sys
import threading
import time

import webview

PAGE = b"""<!doctype html><meta charset="utf-8"><title>spike</title>
<video id="v"></video><input type="file" id="f">
<script>
window.previous = localStorage.getItem("spike") || "";
localStorage.setItem("spike", "kept");
</script>"""

PROBE = """({
  h264: document.getElementById("v").canPlayType('video/mp4; codecs="avc1.42E01E, mp4a.40.2"'),
  previous: window.previous,
  fileInput: !!document.getElementById("f"),
  clipboard: typeof (navigator.clipboard && navigator.clipboard.readText),
  userAgent: navigator.userAgent
})"""


class Page(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(PAGE)

    def log_message(self, *args):
        pass


def main() -> int:
    out, storage = sys.argv[1], sys.argv[2]
    result: dict = {"python": sys.version.split()[0], "pywebview": getattr(webview, "__version__", "?")}
    shell32 = ctypes.windll.shell32
    shell32.SetCurrentProcessExplicitAppUserModelID("Dubber.App")
    got = ctypes.c_wchar_p()
    shell32.GetCurrentProcessExplicitAppUserModelID(ctypes.byref(got))
    result["aumid"] = got.value

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 8765), Page)  # fixed, like Dubber: storage is per origin
    threading.Thread(target=server.serve_forever, daemon=True).start()
    webview.settings["ALLOW_DOWNLOADS"] = True
    window = webview.create_window("Dubber spike", f"http://127.0.0.1:{server.server_address[1]}/")

    def probe() -> None:
        try:
            for _ in range(100):
                if window.evaluate_js("document.readyState") == "complete":
                    break
                time.sleep(0.2)
            result.update(window.evaluate_js(PROBE))
            result["engine"] = getattr(webview, "renderer", None) or getattr(webview.guilib, "renderer", "?")
            time.sleep(5)  # WebView2 writes localStorage to disk lazily
        except Exception as exc:  # report, don't hang
            result["error"] = repr(exc)
        finally:
            window.destroy()

    threading.Timer(90, lambda: window.destroy()).start()  # never hang the CI job
    webview.start(probe, gui="edgechromium", private_mode=False, storage_path=storage)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print(json.dumps(result, indent=2))
    return 0 if "error" not in result else 1


if __name__ == "__main__":
    raise SystemExit(main())
