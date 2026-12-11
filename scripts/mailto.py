#!/usr/bin/env python3
"""Turn drafted letters into one-tap links: email opens the person's own mail app prefilled;
web-form letters get an "open form" button plus a copy button for the text.

Input: JSON list (file or stdin). Each item:
  email:    {"label": "...", "to": "District43@council.nyc.gov", "subject": "...", "body": "..."}
  web form: {"label": "Governor Hochul (web form)", "url": "https://...", "subject": "...", "body": "..."}
  optional: "cc", "bcc", "note" (one line shown under the button, any language)

Usage (write the JSON and the page in a temp/scratch folder, never inside the skill folder):
  python3 -I mailto.py /tmp/jacky/emails.json                        # Markdown links
  python3 -I mailto.py /tmp/jacky/emails.json --html /tmp/jacky/send.html [--zh]
The page shows every letter in full with Send / Open form / Copy buttons, so it also works
when a mail app ignores a long body. --zh puts the page's instructions in Chinese.
"""
import html
import json
import sys
from urllib.parse import quote

LONG = 1800  # some mail apps drop bodies on very long mailto links


def link(e):
    body = e.get("body", "").replace("\r\n", "\n").replace("\n", "\r\n")  # RFC 6068 line breaks
    params = [("subject", e.get("subject", "")), ("body", body)]
    for k in ("cc", "bcc"):
        if e.get(k):
            params.append((k, e[k]))
    q = "&".join(f"{k}={quote(v, safe='')}" for k, v in params if v)
    return f"mailto:{quote(e['to'], safe='@,')}?{q}"


TXT = {
    "en": dict(title="Your letters for Jacky Liang",
               intro="Tap Send: your mail app opens with the letter filled in. Read it, change anything, then send. "
                     "For web forms, tap Copy, then Open form and paste.",
               send="Send email", form="Open form", copy="Copy text", copied="Copied", to="To"),
    "zh": dict(title="为梁杰财写的信",
               intro="点「发送邮件」，你的邮箱 App 会打开并填好这封信。读一遍、改成你自己的话，再发送。"
                     "网页表单：先点「复制文字」，再点「打开表单」粘贴。",
               send="发送邮件", form="打开表单", copy="复制文字", copied="已复制", to="收件"),
}


def main():
    a = sys.argv[1:]
    src = a[0] if a and not a[0].startswith("--") else None
    data = json.load(open(src, encoding="utf-8")) if src else json.load(sys.stdin)
    out = a[a.index("--html") + 1] if "--html" in a else None
    t = TXT["zh" if "--zh" in a else "en"]
    for e in data:
        if e.get("to"):
            u = link(e)
            warn = "  (long link: if the body comes up empty, use the page or copy-paste)" if len(u) > LONG else ""
            print(f"- [{e.get('label', e['to'])}]({u}){warn}")
        elif e.get("url"):
            print(f"- {e.get('label', 'Web form')}: open {e['url']} and paste the letter text")
    if not out:
        return
    cards = []
    for i, e in enumerate(data):
        btn = (f'<a class="btn" href="{html.escape(link(e))}">{t["send"]}</a>' if e.get("to")
               else f'<a class="btn" href="{html.escape(e.get("url", "#"))}" target="_blank" rel="noopener">{t["form"]}</a>')
        dest = html.escape(e.get("to") or e.get("url", ""))
        note = f'<p class="note">{html.escape(e["note"])}</p>' if e.get("note") else ""
        cards.append(f"""<section class="card"><h2>{html.escape(e.get('label', ''))}</h2>
<p class="meta">{t['to']}: {dest}<br>Subject: {html.escape(e.get('subject', ''))}</p>{note}
<div class="row">{btn}<button class="btn ghost" data-i="{i}">{t['copy']}</button></div>
<pre id="b{i}">{html.escape(e.get('body', ''))}</pre></section>""")
    page = f"""<!doctype html><html lang="{'zh' if '--zh' in a else 'en'}"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title>
<style>body{{font:16px/1.5 -apple-system,system-ui,"PingFang SC",sans-serif;max-width:640px;margin:24px auto;padding:0 16px;color:#111}}
h1{{font-size:22px}}.card{{border:1px solid #ddd;border-radius:8px;padding:14px 16px;margin:14px 0}}
.card h2{{font-size:17px;margin:0 0 4px}}.meta,.note{{color:#555;font-size:14px;margin:4px 0}}
.row{{display:flex;gap:8px;margin:10px 0}}.btn{{background:#111;color:#fff;border:0;border-radius:8px;padding:10px 14px;
font:600 15px system-ui;text-decoration:none;cursor:pointer}}.ghost{{background:#fff;color:#111;border:1px solid #111}}
pre{{white-space:pre-wrap;background:#f6f6f6;border-radius:8px;padding:12px;font:14px/1.5 ui-monospace,Menlo,monospace}}</style>
<h1>{t['title']}</h1><p>{t['intro']}</p>
{''.join(cards)}
<script>document.querySelectorAll('button[data-i]').forEach(b=>b.onclick=()=>{{
navigator.clipboard.writeText(document.getElementById('b'+b.dataset.i).innerText).then(()=>{{b.textContent='{t['copied']}'}})}})</script></html>"""
    open(out, "w", encoding="utf-8").write(page)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
