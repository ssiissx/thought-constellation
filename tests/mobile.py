"""Run from the repository root with Python, playwright and Chromium."""
import shutil
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=shutil.which("chromium"))
    page = browser.new_page(viewport={"width": 360, "height": 800})
    page.set_default_timeout(6000)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    url = f"http://localhost:{server.server_port}/"
    page.goto(url)
    page.click("a.today")
    page.wait_for_function("localStorage.getItem('tc.recent') !== null")
    page.go_back()
    page.click('[data-filter="recent"]')
    assert page.locator(".list .row").count() == 1
    page.on("dialog", lambda dialog: dialog.accept())
    page.click('[data-act="eraseRecent"]')
    assert page.evaluate("localStorage.getItem('tc.recent')") == "[]"
    assert not errors, errors
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    browser.close()
server.shutdown()
