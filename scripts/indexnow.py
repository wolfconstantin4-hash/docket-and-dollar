"""Tell IndexNow (Bing and others) which pages changed. Run by .github/workflows/indexnow.yml after a push.

Usage: indexnow.py OLD_COMMIT   pages whose main content changed since that commit (data/page_dates.json)
       indexnow.py --all        every page in the sitemap
Add --dry-run to print the pages without sending."""
import json, os, re, subprocess, sys, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
HOST = open(os.path.join(DOCS, "CNAME")).read().strip()
SITE = f"https://{HOST}/"
ENDPOINT = "https://api.indexnow.org/indexnow"
WAIT_SECONDS = 900


def find_key():
    for f in sorted(os.listdir(DOCS)):
        m = re.fullmatch(r"([0-9a-f]{32})\.txt", f)
        if m and open(os.path.join(DOCS, f)).read().strip() == m[1]:
            return m[1]
    sys.exit("No IndexNow key file found in docs/")


def changed_since(commit):
    new = json.load(open(os.path.join(ROOT, "data", "page_dates.json")))
    r = subprocess.run(["git", "show", f"{commit}:data/page_dates.json"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"Cannot read page_dates.json at {commit}: {r.stderr.strip()}")
    old = json.loads(r.stdout)
    # Compare content hashes, so a design-only change is not reported. Removed pages are reported too.
    return sorted(u for u in old.keys() | new.keys() if old.get(u, [None])[0] != new.get(u, [None])[0])


def wait_until_live(urls):
    """GitHub Pages publishes a minute or so after the push: wait until a changed page is the new version."""
    for u in urls:
        fn = os.path.join(DOCS, u[len(SITE):], "index.html")
        if os.path.exists(fn):
            break
    else:
        return
    want = open(fn, "rb").read()
    end = time.time() + WAIT_SECONDS
    while time.time() < end:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "docketanddollar-indexnow"})
            if urllib.request.urlopen(req, timeout=30).read() == want:
                return
        except OSError as e:
            print("Waiting:", e)
        time.sleep(20)
    print("The new version was not seen in time (a later push may have replaced it). Sending anyway.")


def main():
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    if len(args) != 1:
        sys.exit(__doc__)
    if args[0] == "--all":
        urls = re.findall(r"<loc>(.*?)</loc>", open(os.path.join(DOCS, "sitemap.xml")).read())
    else:
        urls = changed_since(args[0])
    urls = [u for u in urls if u.startswith(SITE)]
    key = find_key()
    print(f"{len(urls)} page(s) to report")
    print("\n".join(urls[:50]))
    if not urls or "--dry-run" in sys.argv:
        return
    wait_until_live(urls)
    body = json.dumps({"host": HOST, "key": key, "keyLocation": f"{SITE}{key}.txt", "urlList": urls[:10000]}).encode()
    req = urllib.request.Request(ENDPOINT, body, {"Content-Type": "application/json; charset=utf-8"})
    # A new key can take a few minutes to be checked, so retry that and temporary errors.
    for attempt in range(1, 7):
        try:
            print("IndexNow answered", urllib.request.urlopen(req, timeout=60).status)
            return
        except urllib.error.HTTPError as e:
            msg = f"{e.code} {e.read().decode(errors='replace')[:500]}"
            retry = "SiteVerificationNotCompleted" in msg or e.code >= 500
        except OSError as e:
            msg, retry = str(e), True
        print(f"Attempt {attempt} failed: {msg}")
        if not retry or attempt == 6:
            sys.exit("IndexNow did not accept the pages")
        time.sleep(150)


main()
