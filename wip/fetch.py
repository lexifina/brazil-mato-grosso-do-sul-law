"""Private (not published). Fetches the Leis Complementares of Mato Grosso do Sul from the state's legislation base
(aacpdappls.net.ms.gov.br, Governadoria, Lotus Notes).

    python -X utf8 fetch.py [--limit N]

One process, one request at a time, 3 s between requests (robots.txt 404: no rules). The list is the view "Lei
Complementar" expanded (?OpenView&ExpandView&Start=1, 31, 61, ... until a page brings no new document); then each
document (?OpenDocument). Cache: .cache/raw/<sha256(url)>, .cache/requests.jsonl, .cache/lc-index.json. Stops on
403/429/5xx or an empty reply.
"""
import argparse, hashlib, html, json, os, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / '.cache'
RAW = CACHE / 'raw'
RAW.mkdir(parents=True, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
HOST = 'https://aacpdappls.net.ms.gov.br'
VIEW = HOST + '/appls/legislacao/secoge/govato.nsf/Lei%20Complementar?OpenView&ExpandView'
_last = [0.0]


def get(url, delay=3.0):
    p = RAW / hashlib.sha256(url.encode()).hexdigest()
    if p.exists():
        return p.read_bytes()
    code = ''
    for i in range(3):
        w = delay - (time.time() - _last[0])
        if w > 0:
            time.sleep(w)
        r = subprocess.run(['curl', '-sS', '-L', '--compressed', '-m', '120', '-A', UA, '-o', str(p) + '.tmp',
                            '-w', '%{http_code}', url], capture_output=True)
        _last[0] = time.time()
        code = r.stdout.decode().strip()
        with open(CACHE / 'requests.jsonl', 'a', encoding='utf-8') as f:
            f.write(json.dumps({'url': url, 'status': code, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}) + '\n')
        if code == '200':
            b = Path(str(p) + '.tmp').read_bytes()
            if len(b) < 200:
                raise SystemExit(f'{url}: empty reply, stopping this host')
            os.replace(str(p) + '.tmp', p)
            return b
        if code in ('403', '429') or code.startswith('5') or code == '000':
            raise SystemExit(f'{url}: HTTP {code}, stopping this host')
        time.sleep(10 * (i + 1))
    raise SystemExit(f'{url}: {code}')


def docs_of(b):
    s = b.decode('cp1252', 'replace')
    out = []
    for h, t in re.findall(r'(?is)<a\b[^>]*href="([^"]+\?OpenDocument)"[^>]*>(.*?)</a>', s):
        out.append((HOST + html.unescape(h), re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--limit', type=int, default=0)
    a = ap.parse_args()
    # The view is grouped by year: Start=k opens year k (1 = the newest) and shows 30 rows from there; a year longer
    # than one page goes on at Start=k.<n>. Walk the years until a page brings no new document.
    rows, seen, k = [], set(), 1
    while True:
        start, got = str(k), 0
        while True:
            page = get(f'{VIEW}&Start={start}')
            s = page.decode('cp1252', 'replace')
            new = [d for d in docs_of(page) if d[0] not in seen]
            for d in new:
                seen.add(d[0]); rows.append({'url': d[0], 'title': d[1]})
            got += len(new)
            heads = re.findall(r'Collapse=(\d+)#', s)  # the year rows on this page
            if not new or len(set(heads)) > 1 or len(docs_of(page)) < 29:
                break
            start = f'{k}.{sum(1 for r in rows if True) and got + 1}'
        if not got:
            break
        k += 1
    (CACHE / 'lc-index.json').write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding='utf-8')
    print(len(rows), 'documents listed', flush=True)
    todo = rows[:a.limit] if a.limit else rows
    for n, r in enumerate(reversed(todo)):  # the view lists the newest first: fetch the oldest first
        get(r['url'])
        if n % 25 == 0:
            print(n, r['title'][:60], flush=True)
    (CACHE / 'fetch-done').write_text(time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), encoding='utf-8')
    print('done', flush=True)


if __name__ == '__main__':
    sys.exit(main())
