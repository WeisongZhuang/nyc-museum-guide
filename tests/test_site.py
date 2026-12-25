"""在模拟的手机屏幕上检查两种语言。Checks both languages on a phone-sized screen.
    pip install playwright && playwright install chromium
    python3 tests/test_site.py
环境变量 CHROME 可以指定浏览器路径。"""
import functools, http.server, os, re, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{server.server_port}/"

# 从入口大厅到每个开放展厅都要走得到，只坐电梯也一样
REACH = """() => { const M = __t.M, at = __t.startOf(M, __t.find(M, M.start)), open = M.R.filter(r => !r.closed);
  const miss = [], text = [];
  for (const r of open) for (const how of ['fast', 'lift']) {
    const leg = __t.legOf(at, __t.startOf(M, r), how);
    if (!leg) miss.push(how + ' ' + r.f + '/' + r.id); else text.push(...leg.s.map(s => s.t)); }
  return { n: open.length, miss, text: text.join('\\n'), bad: M.bad } }"""

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=os.environ.get("CHROME"),
        args=["--use-gl=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist", "--enable-unsafe-swiftshader"])
    for lang in ("zh", "en"):
        page = browser.new_context(viewport={"width": 390, "height": 780}, has_touch=True, is_mobile=True).new_page()
        errors, hosts = [], set()
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("request", lambda r: hosts.add(r.url.split("/")[2]))
        page.goto(URL + "?lang=" + lang)
        page.wait_for_function("window.__t && __t.DB")
        for museum in ("met", "moma"):
            page.click("#m-" + museum)
            got = page.evaluate(REACH)
            assert not got["miss"] and not got["bad"], got
            words = re.findall("[\u4e00-\u9fff]" if lang == "en" else "[A-Za-z]{3,}", got["text"])
            assert not words, words[:5]
            page.click('[data-tour="0"]')
            page.click("#start")
            step = page.inner_text(".step")
            page.click("#lang")
            page.wait_for_function("t => document.querySelector('.step')?.innerText != t", arg=step)
            page.click("#lang")
            page.wait_for_function("t => document.querySelector('.step')?.innerText == t", arg=step)
            page.click("[data-home]")
            print(lang, museum, got["n"], "galleries reachable")
        assert page.evaluate("document.documentElement.scrollWidth") <= 390
        assert not errors, errors
        assert hosts == {URL.split("/")[2]}, hosts
    browser.close()
print("OK")
