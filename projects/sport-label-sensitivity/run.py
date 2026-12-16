"""Compare ranking concentration under explicit sport label rules."""
import csv
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path):
    with open(path, encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def pairs(rows, key, value):
    result = {}
    for row in rows:
        name = row[key].strip()
        if not name or name in result or not row[value].strip():
            raise ValueError('Empty or duplicate input key, or empty value')
        result[name] = row[value].strip()
    return result


def analyse(rows, rules):
    counts = {k: int(v) for k, v in pairs(rows, 'sport', 'appearances').items()}
    aliases = pairs(rules, 'source', 'target')
    if not counts or min(counts.values()) < 1:
        raise ValueError('Positive appearance counts required')
    if not (set(aliases) | set(aliases.values())) <= counts.keys():
        raise ValueError('Unknown label')
    if set(aliases.values()) & aliases.keys():
        raise ValueError('Use direct mappings to final labels')
    with sqlite3.connect(':memory:') as db:
        db.row_factory = sqlite3.Row
        db.execute('CREATE TABLE entries(scenario TEXT, label TEXT, n INTEGER)')
        for scenario, mapping in [('original', {}), ('mapped', aliases)]:
            db.executemany('INSERT INTO entries VALUES (?,?,?)',
                           [(scenario, mapping.get(k, k), n) for k, n in counts.items()])
        detail = [dict(r) for r in db.execute((ROOT/'groups.sql').read_text())]
    summary = []
    for scenario in ('original', 'mapped'):
        group = [r for r in detail if r['scenario'] == scenario]
        summary.append(dict(scenario=scenario, labels=len(group),
                            appearances=sum(r['appearances'] for r in group),
                            top_three_share=sum(r['share'] for r in group[:3]),
                            concentration=sum(r['share']**2 for r in group)))
    return detail, summary


if __name__ == '__main__':
    reports = analyse(read(sys.argv[1]), read(ROOT/'aliases.csv'))
    (ROOT/'results').mkdir(exist_ok=True)
    for name, rows in zip(('groups', 'summary'), reports):
        with (ROOT/'results'/f'{name}.csv').open('w', encoding='utf-8', newline='') as out:
            writer = csv.DictWriter(out, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
