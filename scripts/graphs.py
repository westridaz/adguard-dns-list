#!/usr/bin/env python3
"""Generate README SVG charts from successful compilation history."""

import json
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 960, 340
LEFT, RIGHT, TOP, BOTTOM = 92, 28, 62, 70
PW = WIDTH - LEFT - RIGHT
PH = HEIGHT - TOP - BOTTOM
BASE = TOP + PH
LOCAL_TZ = ZoneInfo("Europe/Amsterdam")


def parse_timestamp(value):
    value = str(value).strip()
    if value.endswith(" UTC"):
        value = value[:-4] + "+00:00"
    elif value.endswith("Z"):
        value = value[:-1] + "+00:00"
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def load_history():
    data = json.loads((ROOT / 'history.json').read_text(encoding='utf-8'))
    if isinstance(data, dict):
        data = next((data[k] for k in ('history', 'records', 'compilations')
                     if isinstance(data.get(k), list)), None)
    if not isinstance(data, list) or not data:
        raise ValueError('Expected a non-empty history array in history.json')
    rows = []
    for record in data:
        timestamp = next((record[k] for k in ('last_updated', 'timestamp', 'date', 'compiled_at', 'updated_at')
                          if record.get(k)), None)
        if timestamp is None:
            raise ValueError('History record has no recognized timestamp field')
        rows.append((parse_timestamp(timestamp), int(record['blocked_domains']),
                     int(record['added_rules']), abs(int(record['removed_rules']))))
    return sorted(rows, key=lambda row: row[0])[-365:]


def text(x, y, value, size=13, anchor='start', color='#475569', weight='normal'):
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{color}" font-weight="{weight}">'
            f'{escape(str(value))}</text>')


def render(rows, changes=False):
    title = 'Added and removed rules' if changes else 'Unique blocked domains'
    values = [max(r[2], r[3]) if changes else r[1] for r in rows]
    peak = max(1, max(values))
    magnitude = 10 ** (len(str(peak)) - 1)
    step = max(1, ((peak + 4 * magnitude - 1) // (4 * magnitude)) * magnitude)
    ceiling = step * 4
    n = len(rows)
    pitch = PW / n

    def x(i):
        return LEFT + (i + 0.5) * pitch

    def y(v):
        return BASE - v / ceiling * PH

    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
           f'width="{WIDTH}" height="{HEIGHT}" role="img" font-family="Arial, sans-serif">',
           f'<title>{title}</title>',
           '<rect width="100%" height="100%" rx="12" fill="#ffffff" stroke="#cbd5e1"/>',
           text(LEFT, 29, title, 20, color='#0f172a', weight='bold'),
           text(LEFT, 48, f'Last {n} successful compilation(s) | Europe/Amsterdam | chronological order', 12)]
    for i in range(5):
        v = i * step
        yy = y(v)
        svg.append(f'<path d="M {LEFT} {yy:.2f} H {WIDTH-RIGHT}" stroke="#e2e8f0"/>')
        svg.append(text(LEFT-10, yy+4, f'{v:,}', anchor='end'))
    if changes:
        bar = min(18, pitch * 0.36)
        for i, row in enumerate(rows):
            for v, offset, color in ((row[2], -bar, '#238636'), (row[3], 0, '#cf222e')):
                if v:
                    svg.append(f'<rect x="{x(i)+offset:.2f}" y="{y(v):.2f}" width="{bar:.2f}" '
                               f'height="{BASE-y(v):.2f}" fill="{color}"/>')
        svg.extend([text(LEFT, HEIGHT-16, 'Added rules', color='#238636', weight='bold'),
                    text(LEFT+125, HEIGHT-16, 'Removed rules', color='#cf222e', weight='bold')])
    else:
        points = ' '.join(f'{x(i):.2f},{y(r[1]):.2f}' for i, r in enumerate(rows))
        svg.append(f'<polyline points="{points}" fill="none" stroke="#0969da" stroke-width="3" stroke-linejoin="round"/>')
        if n <= 40:
            svg.extend(f'<circle cx="{x(i):.2f}" cy="{y(r[1]):.2f}" r="3" fill="#0969da"/>' for i, r in enumerate(rows))
        svg.append(text(LEFT, HEIGHT-16, f'Latest: {rows[-1][1]:,} blocked domains', color='#0969da', weight='bold'))
    ticks = sorted({round(i * (n-1) / 4) for i in range(5)})
    for i in ticks:
        local = rows[i][0].astimezone(LOCAL_TZ)
        svg.append(text(x(i), BASE+20, local.strftime('%Y-%m-%d'), 11, 'middle'))
        svg.append(text(x(i), BASE+35, local.strftime('%H:%M %Z'), 10, 'middle'))
    svg.append('</svg>')
    return '\n'.join(svg) + '\n'


def main():
    rows = load_history()
    assets = ROOT / 'assets'
    assets.mkdir(exist_ok=True)
    for name, changes in (('blocklist-growth.svg', False), ('compilation-changes.svg', True)):
        (assets / name).write_text(render(rows, changes), encoding='utf-8')
        print(f'Generated assets/{name}')


if __name__ == '__main__':
    main()
