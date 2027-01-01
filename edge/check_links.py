#!/usr/bin/env python3
"""Check every link in README.md and docs/*.md and publish the result.

Design:
  - a badge at the top of each docs page
    (alive/total + last-check date, shields.io, colour 966600)
  - only definitely-dead links (HTTP 404/410) get a red badge inline,
    so pages stay light and scrollable
  - the full per-link report lives in docs/link-status.md

Nothing is ever deleted here; the report is for a human decision.
A link being reachable from GitHub Actions does not prove it works
from inside Iran, and vice versa.

Stdlib only. Run from the repo root:  python3 edge/check_links.py
Optional: GITHUB_TOKEN env enables "stale repo" detection for
raw.githubusercontent.com links (source repo not pushed in 180+ days).
"""

import concurrent.futures
import datetime
import json
import os
import pathlib
import re
import ssl
import time
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path.cwd()
TODAY = datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y")
TIMEOUT = 12
WORKERS = 4
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/159.0.8154.112 Safari/537.36")

# Decorative images are not subscription/content links; checking them
# would only add noise (and hundreds of flag/badge requests).
SKIP_HOSTS = {"img.shields.io", "flagcdn.com", "latex.codecogs.com"}

BADGES = {
    "ok": "https://img.shields.io/badge/200-2ea44f?style=flat-square",
    "dead": "https://img.shields.io/badge/404-c0392b?style=flat-square",
    "empty": "https://img.shields.io/badge/empty-966600?style=flat-square",
    "stale": "https://img.shields.io/badge/stale-966600?style=flat-square",
    "unreachable": "https://img.shields.io/badge/timeout-966600?style=flat-square",
}
DEAD_BADGE_RE = re.compile(
    r"!\[(?:404|410)\]\(https://img\.shields\.io/badge/(?:404|410)-[0-9a-fA-F]+\?style=flat-square\)\s*"
)
URL_RE = re.compile(r"https?://[^\s<>\"'\)\]]+")
SUMMARY_START = "<!-- link-status:start -->"
SUMMARY_END = "<!-- link-status:end -->"


def badge(label, colour):
    return f"https://img.shields.io/badge/{label}-{colour}?style=flat-square"


def clean_url(url):
    return url.rstrip(".,;`")


def is_skipped(url):
    host = urllib.parse.urlparse(url).netloc.lower()
    return host in SKIP_HOSTS or "user-attachments" in url


def request(url, method):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as resp:
        size = resp.headers.get("Content-Length")
        body_len = None
        if method == "GET":
            body_len = len(resp.read(65536))
        return {
            "status": resp.status,
            "final": resp.geturl(),
            "size": int(size) if size and size.isdigit() else body_len,
        }


def check(url):
    """Return dict: category, status, size, detail."""
    try:
        result = request(url, "HEAD")
    except urllib.error.HTTPError as exc:
        result = {"status": exc.code, "final": url, "size": None}
        if exc.code in (403, 405, 501):  # many hosts refuse HEAD; try GET
            try:
                result = request(url, "GET")
            except urllib.error.HTTPError as exc2:
                result = {"status": exc2.code, "final": url, "size": None}
            except Exception as exc2:  # noqa: BLE001 - report, don't crash
                return {"category": "unreachable", "status": None,
                        "size": None, "detail": type(exc2).__name__}
    except Exception as exc:  # noqa: BLE001
        try:
            result = request(url, "GET")
        except urllib.error.HTTPError as exc2:
            result = {"status": exc2.code, "final": url, "size": None}
        except Exception as exc2:  # noqa: BLE001
            return {"category": "unreachable", "status": None,
                    "size": None, "detail": type(exc2).__name__}

    status, size = result["status"], result["size"]
    text_like = urllib.parse.urlparse(url).path.lower().endswith(
        (".txt", ".json", ".yml", ".yaml", ".md", ".csv"))
    if status in (404, 410):
        category = "dead"
    elif 200 <= status < 400:
        category = "empty" if size == 0 and text_like else "ok"
    else:
        category = "http-error"
    return {"category": category, "status": status, "size": size,
            "detail": "" if result["final"] == url else f"-> {result['final']}"}


def stale_repos(urls):
    """With a token, flag raw.githubusercontent repos idle for 180+ days."""
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return set()
    repos = set()
    for url in urls:
        m = re.match(r"https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/", url)
        if m:
            repos.add(f"{m.group(1)}/{m.group(2)}")
    stale = set()
    cutoff = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=180)
    for repo in sorted(repos):
        req = urllib.request.Request(
            f"https://api.github.com/repos/{repo}",
            headers={"User-Agent": UA, "Authorization": f"Bearer {token}",
                     "Accept": "application/vnd.github+json"})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                pushed = json.load(resp).get("pushed_at", "")
            when = datetime.datetime.fromisoformat(pushed.replace("Z", "+00:00"))
            if when < cutoff:
                stale.add(repo)
        except Exception:  # noqa: BLE001 - stale check is best-effort
            pass
    return stale


def main():
    files = [ROOT / "README.md"] + sorted(
        p for p in (ROOT / "docs").glob("*.md") if p.name != "link-status.md")
    texts = {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8")
             for p in files}

    url_files = {}
    for name, text in texts.items():
        for url in {clean_url(u) for u in URL_RE.findall(text)}:
            if not is_skipped(url):
                url_files.setdefault(url, set()).add(name)

    urls = sorted(url_files)
    print(f"checking {len(urls)} unique links from {len(files)} files...")
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for url, result in zip(urls, pool.map(check, urls)):
            results[url] = result
    # A single timeout through a proxy proves nothing; retry those once.
    retry = [u for u in urls if results[u]["category"] == "unreachable"]
    if retry:
        print(f"retrying {len(retry)} unreachable links once...")
        time.sleep(2)
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            for url, result in zip(retry, pool.map(check, retry)):
                if result["category"] != "unreachable":
                    results[url] = result

    stale = stale_repos(urls)
    for url in urls:
        m = re.match(r"https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/", url)
        if m and f"{m.group(1)}/{m.group(2)}" in stale \
                and results[url]["category"] == "ok":
            results[url]["category"] = "stale"

    counts = {}
    for r in results.values():
        counts[r["category"]] = counts.get(r["category"], 0) + 1
    print("result:", counts)

    dead_urls = {u for u, r in results.items() if r["category"] == "dead"}

    # --- per-file summary badge + inline dead badges ---------------------
    for name, text in texts.items():
        if not name.startswith("docs/"):
            continue
        file_urls = [u for u in urls if name in url_files[u]]
        alive = sum(1 for u in file_urls
                    if results[u]["category"] in ("ok", "stale"))
        # one unified header row: clickable badges in bright gold
        # (C39026), info badges in dark gold (966600)
        summary = (
            f"{SUMMARY_START}\n"
            f"[![Home]({badge('%E2%86%90_Home', 'C39026')})](../README.md) "
            f"![links]({badge(f'links-{alive}%2F{len(file_urls)}', '966600')}) "
            f"![checked]({badge('checked-' + TODAY.replace(' ', '_'), '966600')}) "
            f"[![Link Status]({badge('Link_Status-View', 'C39026')})]"
            f"(link-status.md)\n"
            f"{SUMMARY_END}\n"
        )
        # drop the old block with its surrounding blank lines so weekly
        # runs stay idempotent, plus the legacy text nav line the Home
        # badge replaces
        text = re.sub(r"\n*" + re.escape(SUMMARY_START) + r".*?"
                      + re.escape(SUMMARY_END) + r"\n*",
                      "\n", text, flags=re.S)
        text = re.sub(r"^\[← بازگشت به صفحه اصلی\]\(\.\./README\.md\)\n+",
                      "", text, flags=re.M)
        text = DEAD_BADGE_RE.sub("", text)

        # reference labels whose target is dead (e.g. country tables)
        dead_labels = set()
        for m in re.finditer(r"^\[([^\]]+)\]:\s*(\S+)", text, re.M):
            if clean_url(m.group(2)) in dead_urls:
                dead_labels.add(m.group(1).lower())

        out_lines, in_fence = [], False
        for line in text.splitlines():
            if line.strip().startswith("```"):
                in_fence = not in_fence
                out_lines.append(line)
                continue
            if not in_fence and not re.match(r"^\[[^\]]+\]:", line):
                literal_dead = any(u in line for u in dead_urls)
                ref_dead = any(
                    label.lower() in dead_labels
                    for label in re.findall(r"\]\[([^\]]+)\]", line))
                if literal_dead or ref_dead:
                    mark = f"![404]({BADGES['dead']}) "
                    if line.lstrip().startswith("|"):
                        line = re.sub(r"(\|\s*)(\[)", r"\1" + mark + r"\2",
                                      line, count=1) \
                            if "[" in line else line
                    else:
                        stripped = line.lstrip("> ").lstrip()
                        prefix = line[:len(line) - len(stripped)]
                        line = prefix + mark + stripped
            out_lines.append(line)
        text = "\n".join(out_lines) + "\n"

        # header block goes at the very top, one blank line after it
        text = summary + "\n" + text.lstrip("\n")
        (ROOT / name).write_text("".join(lines), encoding="utf-8")

    # --- full report ------------------------------------------------------
    def row(url):
        r = results[url]
        label = str(r["status"]) if r["status"] else r["category"]
        colour = {"ok": "2ea44f", "dead": "c0392b"}.get(r["category"], "966600")
        size = "" if r["size"] is None else f"{r['size']:,}"
        return (f"| ![{label}]({badge(label, colour)}) | {url} | {size} | "
                f"{r['detail']} |")

    report = [
        '<p align="left">',
        '  <img src="https://latex.codecogs.com/svg.image?\\huge&space;'
        '{\\color{&hash;C39026}\\mathrm{LINK}\\;'
        '{\\color{&hash;966600}\\mathrm{STATUS}}" width="220px" </p>',
        "",
        "[← بازگشت به صفحه اصلی](../README.md)",
        "",
        f"![checked]({badge('checked-' + TODAY.replace(' ', '_'), '966600')}) "
        f"![links]({badge(f'links-{counts.get(chr(111)+chr(107),0)}%2F{len(urls)}', '966600')})",
        "",
        "> [!WARNING]",
        ">",
        "> نتیجه چک خودکار لینک‌هاست و هیچ لینکی خودکار حذف نمی‌شه؛",
        "> تصمیم حذف یا نگه داشتن هر لینک با صاحب ریپوست.",
        "> سالم بودن لینک از سمت سرور گیت‌هاب یعنی فایلش وجود داره،",
        "> نه لزوماً اینکه داخل ایران هم کار می‌کنه.",
        "",
        "## معنی وضعیت‌ها",
        "",
        "- ![200](https://img.shields.io/badge/200-2ea44f?style=flat-square)"
        " لینک سالمه، استفاده کن",
        "- ![404](https://img.shields.io/badge/404-c0392b?style=flat-square)"
        " و ![410](https://img.shields.io/badge/410-c0392b?style=flat-square)"
        " فایل حذف شده؛ لینک مرده‌ست<br>از یه لینک دیگه استفاده کن",
        "- ![403](https://img.shields.io/badge/403-966600?style=flat-square)"
        " و ![429](https://img.shields.io/badge/429-966600?style=flat-square)"
        " و ![500](https://img.shields.io/badge/500-966600?style=flat-square)"
        " خطای موقت سروره<br>بعداً دوباره امتحان کن",
        "- ![timeout](https://img.shields.io/badge/timeout-966600?style=flat-square)"
        " سرور جواب نداد؛ ممکنه موقت باشه",
        "- ![empty](https://img.shields.io/badge/empty-966600?style=flat-square)"
        " فایل هست ولی خالیه",
        "- ![stale](https://img.shields.io/badge/stale-966600?style=flat-square)"
        " کار می‌کنه ولی منبعش مدت‌هاست<br>به‌روز نشده، شاید قدیمی باشه",
        "",
        "| **وضعیت** | **تعداد** |",
        "| ------ | ------ |",
    ]
    for category in ("ok", "dead", "empty", "stale", "http-error", "unreachable"):
        if counts.get(category):
            report.append(f"| {category} | {counts[category]} |")
    report.append("")

    for category, title in (("dead", "Dead links (404/410)"),
                            ("empty", "Empty responses"),
                            ("http-error", "HTTP errors"),
                            ("unreachable", "Unreachable / timeout"),
                            ("stale", "Stale source repos")):
        group = [u for u in urls if results[u]["category"] == category]
        if not group:
            continue
        report += [f"## {title} ({len(group)})", "",
                   "| وضعیت | لینک | حجم | توضیح |",
                   "| :---- | :--- | ---: | :---- |"]
        report += [row(u) for u in group]
        report.append("")

    report += ["## All links by file", ""]
    for name in sorted(texts):
        file_urls = [u for u in urls if name in url_files[u]]
        if not file_urls:
            continue
        alive = sum(1 for u in file_urls
                    if results[u]["category"] in ("ok", "stale"))
        report += [f"<details>", f"<summary>{name} — {alive}/{len(file_urls)} alive</summary>",
                   "", "| وضعیت | لینک | حجم | توضیح |",
                   "| :---- | :--- | ---: | :---- |"]
        report += [row(u) for u in file_urls]
        report += ["", "</details>", ""]

    (ROOT / "docs" / "link-status.md").write_text(
        "\n".join(report) + "\n", encoding="utf-8")
    print(f"wrote docs/link-status.md and updated {len(texts) - 1} docs pages")


if __name__ == "__main__":
    main()
