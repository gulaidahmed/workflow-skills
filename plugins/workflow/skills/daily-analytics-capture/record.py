"""Records social media numbers in CSV tables, and writes the weekly review from them.

Run from the project folder (the tables go in its `analytics/` folder, made if missing):
    python3 record.py account PLATFORM FILE.json   # {"followers": 1200, "likes": 5400, "posts": 12}
    python3 record.py posts PLATFORM FILE.json     # [{"id": "...", "posted": "2026-12-01 21:24", "caption": "...",
                                                   #   "views": 1000, "likes": 50, ...}, ...]
    python3 record.py review [YYYY-MM-DD]          # writes analytics/reviews/DATE.md (default: today)

A post gets a new row only when one of its numbers changed since its last row, so a daily run stays
small. Numbers must be copied from the page as shown: "12.3K" and "1,234" are turned into numbers
here, and a missing number stays blank. Standard library only.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

DIR = Path.cwd() / 'analytics'
ACCOUNT = ['snapshot', 'platform', 'metric', 'value']
POST_NUMBERS = ['views', 'likes', 'comments', 'shares', 'saves', 'avg_watch_s', 'watched_full_pct', 'new_followers']
POSTS = ['snapshot', 'platform', 'post_id', 'posted', 'caption', *POST_NUMBERS]


def number(value) -> str:
    """'12.3K' -> '12300', '1,234' -> '1234', '4.5%' -> '4.5', '' or None -> ''."""
    if value is None or str(value).strip() in ('', '-', '--'):
        return ''
    text = str(value).strip().replace(',', '').replace('%', '').replace('s', '')
    m = re.fullmatch(r'(-?\d+(?:\.\d+)?)\s*([KkMmBb]?)', text)
    if not m:
        sys.exit(f'not a number: {value!r}')
    scaled = float(m.group(1)) * {'': 1, 'k': 1e3, 'm': 1e6, 'b': 1e9}[m.group(2).lower()]
    return str(int(scaled)) if scaled == int(scaled) else str(round(scaled, 2))


def read(path: Path) -> list[dict]:
    return list(csv.DictReader(path.open(encoding='utf-8'))) if path.exists() else []


def append(path: Path, header: list[str], rows: list[dict]) -> None:
    new = not path.exists()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=header)
        if new:
            writer.writeheader()
        writer.writerows(rows)


def now() -> str:
    return datetime.now().strftime('%Y-%m-%d %H:%M')


def record_account(platform: str, data: dict) -> None:
    rows = [{'snapshot': now(), 'platform': platform, 'metric': k, 'value': number(v)} for k, v in data.items()]
    append(DIR / 'account-stats.csv', ACCOUNT, [r for r in rows if r['value'] != ''])
    print(f'{platform}: ' + ', '.join(f"{r['metric']} {r['value']}" for r in rows))


def record_posts(platform: str, posts: list[dict]) -> None:
    path = DIR / f'{platform}-posts.csv'
    last = {r['post_id']: r for r in read(path)}
    rows, unchanged = [], 0
    for post in posts:
        row = {'snapshot': now(), 'platform': platform, 'post_id': str(post['id']), 'posted': post.get('posted', ''),
               'caption': ' '.join(str(post.get('caption', '')).split())[:80],
               **{k: number(post.get(k)) for k in POST_NUMBERS}}
        before = last.get(row['post_id'])
        if before and all(before.get(k, '') == row[k] for k in POST_NUMBERS):
            unchanged += 1
            continue
        rows.append(row)
    append(path, POSTS, rows)
    print(f'{platform}: {len(posts)} posts read, {len(rows)} changed, {unchanged} unchanged')


def latest(rows: list[dict], key: str, before: str | None = None) -> dict:
    """The last row for each `key`, optionally only rows with a snapshot before a date."""
    out = {}
    for r in rows:
        if before is None or r['snapshot'] < before:
            out[r[key]] = r
    return out


def review(day: date) -> None:
    start = (day - timedelta(days=7)).isoformat()
    lines = [f'# Weekly review, {day.isoformat()}', '', f'The week from {start} to {day.isoformat()}, from `analytics/`.', '']
    stats = read(DIR / 'account-stats.csv')
    lines += ['## Followers', '', '| Platform | A week ago | Now | Change |', '|---|---|---|---|']
    for platform in sorted({r['platform'] for r in stats}):
        mine = [r for r in stats if r['platform'] == platform and r['metric'] == 'followers']
        if not mine:
            continue
        then = [r for r in mine if r['snapshot'] < start]
        a, b = (then[-1]['value'] if then else mine[0]['value']), mine[-1]['value']
        lines.append(f'| {platform} | {a} | {b} | {int(float(b)) - int(float(a)):+,} |')
    for path in sorted(DIR.glob('*-posts.csv')):
        rows = read(path)
        now_, then_ = latest(rows, 'post_id'), latest(rows, 'post_id', start)
        gained = []
        for pid, r in now_.items():
            views = float(r['views'] or 0) - float((then_.get(pid) or {}).get('views') or 0)
            gained.append((views, r))
        gained.sort(key=lambda g: -g[0])
        platform = path.stem.removesuffix('-posts')
        lines += ['', f'## {platform}: views gained this week', '', '| Post | Posted | Views gained | Total | Avg watch (s) | Finished % |',
                  '|---|---|---|---|---|---|']
        for views, r in gained[:10]:
            lines.append(f"| {r['caption'][:40] or r['post_id']} | {r['posted']} | {int(views):,} | {r['views']} | {r['avg_watch_s']} | {r['watched_full_pct']} |")
    lines += ['', '## What stands out', '', '(The agent adds at most 4 bullets here, from the numbers only.)', '',
              '## Decision for next week', '', '(One change to try, chosen by the user.)', '']
    out = DIR / 'reviews' / f'{day.isoformat()}.md'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text('\n'.join(lines), encoding='utf-8')
    print(f'wrote {out.relative_to(Path.cwd())}')


def main() -> None:
    args = sys.argv[1:]
    if len(args) == 3 and args[0] in ('account', 'posts'):
        data = json.loads(Path(args[2]).read_text(encoding='utf-8'))
        (record_account if args[0] == 'account' else record_posts)(args[1].lower(), data)
    elif args[:1] == ['review'] and len(args) <= 2:
        review(date.fromisoformat(args[1]) if len(args) == 2 else date.today())
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
