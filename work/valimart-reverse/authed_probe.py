#!/usr/bin/env python3
"""复用本机真实 Chrome(9222 CDP) 的登录态做只读观察。
红线：不输出 token 本体；不点击生成/下单/支付；只开自己的新标签页，用完即关。"""
import json, re
from playwright.sync_api import sync_playwright

events = []
with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://127.0.0.1:9223")
    ctx = browser.contexts[0]

    def on_response(r):
        try:
            rq = r.request
            if rq.resource_type not in ("xhr", "fetch"):
                return
            u = r.url
            if "valimart" not in u and "pubdata" not in u:
                return
            e = {"url": u, "status": r.status, "method": rq.method}
            hdrs = {k.lower(): v for k, v in (rq.headers or {}).items()}
            auth = hdrs.get("authorization", "")
            e["auth_header"] = ("Bearer ***len=%d head=%s..%s" % (len(auth), auth[:7], auth[-4:])) if auth else ""
            try:
                e["post_data"] = re.sub(r"\d{7,}", "***", (rq.post_data or ""))[:400]
            except Exception:
                e["post_data"] = "<binary>"
            if any(k in u for k in ("/user", "point", "config", "quota", "company", "login")):
                try:
                    e["resp"] = re.sub(r"\d{7,}", "***", r.text())[:900]
                except Exception:
                    e["resp"] = "<unreadable>"
            events.append(e)
        except Exception:
            pass

    page = ctx.new_page()
    page.on("response", on_response)
    try:
        page.goto("https://ai.valimart.net/index", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(12000)
        state = page.evaluate("""() => ({
            url: location.href,
            logged_in_cookie: document.cookie.split(';').some(s => s.trim().startsWith('token=')),
            cookie_keys: document.cookie.split(';').map(s => s.trim().split('=')[0]),
            ls_keys: Object.keys(localStorage),
            user_area_text: (document.querySelector('[class*="user"],[class*="avatar"],[class*="member"]')||{}).innerText || ''
        })""")
    except Exception as ex:
        state = {"error": repr(ex)}
    try:
        page.screenshot(path="dyn/authed-home.png")
    except Exception:
        pass
    finally:
        try:
            page.close()
        except Exception:
            pass
    try:
        browser.close()
    except Exception:
        pass

json.dump({"events": events, "state": state}, open("dyn/authed-probe.json", "w"), ensure_ascii=False, indent=1)
print("== 登录态判定 ==")
print(json.dumps(state, ensure_ascii=False)[:500])
print("== valimart XHR（含鉴权头标记）==")
for e in events:
    print(f"[{e['status']}] {e['method']} {e['url'][8:110]} auth={e['auth_header']}")
