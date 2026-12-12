#!/usr/bin/env python3
"""动态观察 ai.valimart.net 未登录流量：只加载页面，不提交任何表单、不登录、不压测。
产出：network.json（全部请求/响应元数据）、console.log、每步截图。"""
import json, sys, time
from playwright.sync_api import sync_playwright

OUT = "dyn"
BASE = "https://ai.valimart.net"

def main():
    events = []
    console = []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True,
                                    args=["--disable-blink-features=AutomationControlled"])
        ctx = browser.new_context(
            user_agent=("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"),
            viewport={"width": 1440, "height": 900}, locale="zh-CN")
        page = ctx.new_page()

        def on_response(resp):
            try:
                req = resp.request
                entry = {
                    "phase": phase[0], "url": resp.url, "status": resp.status,
                    "method": req.method, "type": req.resource_type,
                    "req_headers": {k: v for k, v in req.headers.items()
                                    if k.lower() in ("authorization", "token", "x-token", "content-type",
                                                     "user-agent", "referer", "origin", "accept",
                                                     "x-requested-with", "access-token", "platform")},
                    "resp_content_type": resp.headers.get("content-type", ""),
                    "server": resp.headers.get("server", ""),
                }
                if req.method == "POST":
                    try:
                        entry["post_data"] = (req.post_data or "")[:1500]
                    except Exception:
                        pass
                if req.resource_type in ("xhr", "fetch"):
                    try:
                        body = resp.text()
                        entry["resp_body_head"] = body[:800]
                    except Exception as e:
                        entry["resp_body_head"] = f"<unreadable: {type(e).__name__}>"
                events.append(entry)
            except Exception:
                pass

        def on_console(msg):
            console.append({"phase": phase[0], "type": msg.type, "text": msg.text[:500]})

        def on_ws(ws):
            events.append({"phase": phase[0], "ws": ws.url})

        phase = ["load"]
        page.on("response", on_response)
        page.on("console", on_console)
        page.on("websocket", on_ws)

        t0 = time.time()
        page.goto(f"{BASE}/index", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(12000)
        phase[0] = "home_settled"
        page.screenshot(path=f"{OUT}/home.png", full_page=False)

        phase[0] = "login_hash"
        page.goto(f"{BASE}/index#login", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(8000)
        page.screenshot(path=f"{OUT}/login.png", full_page=False)

        # 记录最终 DOM 关键状态（仅读取，不交互提交）
        try:
            dom = page.evaluate("""() => ({
                url: location.href,
                title: document.title,
                localStorage: Object.fromEntries(Object.entries(localStorage).map(([k,v]) => [k, String(v).slice(0,200)])),
                sessionStorage: Object.fromEntries(Object.entries(sessionStorage).map(([k,v]) => [k, String(v).slice(0,200)])),
                cookies_seen: document.cookie,
                visible_buttons: Array.from(document.querySelectorAll('button, .btn, [class*="login" i]')).slice(0,25).map(e => (e.innerText||'').trim().slice(0,40)).filter(Boolean)
            })""")
        except Exception as e:
            dom = {"error": str(e)}
        phase[0] = "done"
        browser.close()

    with open(f"{OUT}/network.json", "w") as f:
        json.dump({"events": events, "console": console, "dom": dom,
                   "elapsed_s": round(time.time()-t0, 1)}, f, ensure_ascii=False, indent=1)
    xhr = [e for e in events if e.get("type") in ("xhr", "fetch")]
    print(f"total_events={len(events)} xhr={len(xhr)} console={len(console)}")
    print("--- xhr/fetch summary ---")
    for e in xhr:
        print(f"[{e['status']}] {e['method']} {e['url'][:150]}")

if __name__ == "__main__":
    sys.exit(main())
