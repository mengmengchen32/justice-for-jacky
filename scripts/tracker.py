#!/usr/bin/env python3
"""Pull the latest from the community case tracker for Jacky Jie Cai Liang (梁杰财).

Source: 北美候鸟社区 / Houniao Home tracker, updated several times a day.
  Chinese: https://houniaohome.com/tracker/jacky-liang/
  English: https://houniaohome.com/en/tracker/jacky-liang/

Usage:
  python3 tracker.py status            # headline status, next court dates, fundraiser total
  python3 tracker.py latest [DAYS]     # daily updates, newest first (default 2 days)
  python3 tracker.py events "San Francisco" Oakland [--past]
                                       # upcoming vigils/rallies whose city or address matches a
                                       # whole word or quoted phrase; --past also shows past ones
  python3 tracker.py actions           # public-action, volunteer and help sections (Chinese page)

Standard library only. If the page layout changes, it falls back to printing plain text.
"""
import datetime
import html
import os
import re
import ssl
import sys
import urllib.error
import urllib.request

ZH = "https://houniaohome.com/tracker/jacky-liang/"
EN = "https://houniaohome.com/en/tracker/jacky-liang/"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


def _contexts():
    yield None  # system default
    for cafile in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt",
                   "/usr/local/etc/openssl/cert.pem", "/opt/homebrew/etc/openssl@3/cert.pem"):
        if os.path.exists(cafile):
            yield ssl.create_default_context(cafile=cafile)
    try:
        import certifi  # noqa
        yield ssl.create_default_context(cafile=certifi.where())
    except Exception:
        pass


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    last = None
    for ctx in _contexts():  # some Python installs ship without a certificate store
        try:
            with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
                return r.read().decode("utf-8", "ignore")
        except (ssl.SSLError, urllib.error.URLError) as e:
            last = e
            if "CERTIFICATE" not in str(e).upper():
                raise
    raise last


def to_text(fragment):
    s = re.sub(r"(?is)<(script|style|svg|noscript)[^>]*>.*?</\1>", " ", fragment)
    s = re.sub(r"(?is)<img[^>]*>", " ", s)
    s = re.sub(r'(?is)<a [^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>',
               lambda m: m.group(2) + " [" + m.group(1) + "] ", s)
    s = re.sub(r"(?s)<[^>]+>", "\n", s)
    s = html.unescape(s)
    s = re.sub(r"[ \t ]+", " ", s)
    s = re.sub(r"\n\s*\n+", "\n", s)
    lines = [ln.strip() for ln in s.split("\n")]
    out = []
    for ln in lines:
        if not ln or ln in ("›", "↗", "↓", "(opens in a new tab)", "（在新窗口打开）", "·"):
            continue
        if out and out[-1] == ln:
            continue
        out.append(ln)
    return "\n".join(out)


def section(page, start_id, end_ids):
    i = page.find(f'id="{start_id}"')
    if i < 0:
        return ""
    i = page.rfind("<", 0, i)
    j = len(page)
    for e in end_ids:
        k = page.find(f'id="{e}"', i + 10)
        if 0 < k < j:
            j = page.rfind("<", 0, k)
    return page[i:j]


def cmd_status():
    p = fetch(ZH)
    t = to_text(section(p, "h-summary-panel", ["h-secnav", "h-rallies"]))
    if not t:
        t = to_text(p)[:3000]
    upd = re.search(r'class="tk-updated".*?<time datetime="([^"]+)"', p, re.S)
    print("Source:", ZH)
    if upd:
        print("Updated (UTC):", upd.group(1)[:16].replace("T", " "))
    print(t[:4000])
    sched = to_text(section(p, "h-schedule", ["h-evidence", "h-fund"]))
    if sched:
        print("\n--- Upcoming (后续日程) ---\n" + sched[:2000])


def cmd_latest(days=2):
    p = fetch(EN)
    t = to_text(section(p, "h-daily", ["h-fund", "h-actions"]))
    if not t:
        print(to_text(p)[:6000])
        return
    # Split on month-day headings like "December 11"
    parts = re.split(r"\n(?=(?:January|February|March|April|May|June|July|August|"
                     r"September|October|November|December) \d{1,2}\n)", "\n" + t)
    head, days_txt = parts[0], parts[1:]
    print("Source:", EN)
    print(head.strip()[:300])
    for d in days_txt[:days]:
        print("\n" + d.strip())


def cmd_events(words, include_past=False):
    """Events grouped by day sections on the English page. Words match the city and
    location lines only, as whole words; quote multi-word places ("San Jose")."""
    p = fetch(EN)
    today = datetime.date.today()
    rows = []
    for sec in re.finditer(r'<section class="tk-rally-day" id="rally-day-(\d{4}-\d{2}-\d{2})"(.*?)</section>',
                           p, re.S):
        day = datetime.date.fromisoformat(sec.group(1))
        for ev in re.finditer(r'<details[^>]*id="(event-[^"]+)"[^>]*data-en-event[^>]*>(.*?)</details>',
                              sec.group(2), re.S):
            eid, b = ev.group(1), ev.group(2)
            def grab(cls):
                m = re.search(r'class="' + cls + r'"[^>]*>(.*?)</', b, re.S)
                return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""
            city, title, when = grab("tk-evt-city"), grab("tk-en-title"), grab("tk-en-event-time")
            body = to_text(b.split("</summary>", 1)[-1])
            body = body.split("Link to this gathering")[0].strip()
            loc = ""
            lm = re.search(r"Location:\s*\n?(.+)", body)
            if lm:
                loc = lm.group(1).strip()
            links = list(dict.fromkeys(re.findall(r"\[(https?://[^\]]+)\]", body)))
            rows.append(dict(day=day, eid=eid, city=city, title=title, when=when,
                             loc=loc, body=body, links=links))
    if not rows:
        print("Could not parse events; open", EN + "#h-rallies")
        return
    pats = [re.compile(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])", re.I) for w in words]
    def match(r):
        hay = r["city"] + "\n" + r["loc"]
        return not pats or any(pt.search(hay) for pt in pats)
    hits = [r for r in rows if match(r) and (include_past or r["day"] >= today)]
    print(f"Source: {EN}  ({len(rows)} events; {len(hits)} match {words or 'all'}"
          f"{'' if include_past else f', from {today} on'})")
    for r in sorted(hits, key=lambda r: (r["day"], r["city"])):
        tag = " (PAST)" if r["day"] < today else ""
        print(f"\n[{r['day']:%a %b %d}{tag}] {r['city']}: {r['title']} | {r['when']}")
        if r["loc"]:
            print("  Where:", r["loc"])
        detail = r["body"].replace("Location:\n" + r["loc"], "").replace("Location: " + r["loc"], "")
        detail = detail.replace("\n", " ").strip()
        print("  " + (detail[:600] + ("…" if len(detail) > 600 else "")))
        print("  Tracker:", EN + "#" + r["eid"])
        for u in r["links"][:4]:
            print("  Link:", u)


def cmd_actions():
    p = fetch(ZH)
    for sid, ends in [("h-actions", ["h-help", "h-voices"]),
                      ("h-help", ["h-voices", "h-reach"]),
                      ("h-volunteers", ["h-voices", "h-reach", "h-help"])]:
        t = to_text(section(p, sid, ends))
        if t:
            print(f"\n=== {sid} ===\n{t[:3000]}")


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return
    c = a[0]
    try:
        if c == "status":
            cmd_status()
        elif c == "latest":
            cmd_latest(int(a[1]) if len(a) > 1 else 2)
        elif c == "events":
            cmd_events([w for w in a[1:] if w != "--past"], include_past="--past" in a)
        elif c == "actions":
            cmd_actions()
        else:
            print(__doc__)
    except Exception as e:  # network or layout problems
        print(f"Tracker fetch failed ({e}). Open {ZH} or {EN} in a browser instead.")


if __name__ == "__main__":
    main()
