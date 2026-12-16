"""Recount individual appearances and compare exact fractions with SQL outputs."""
import csv
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

root = Path(__file__).resolve().parent


def load(path):
    with open(path, encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def check(value, expected):
    if abs(Fraction(value) - expected) > Fraction(1, 10**12):
        raise ValueError((value, expected))


source = load(sys.argv[1])
rules = {r['source'].strip(): r['target'].strip() for r in load(root/'aliases.csv')}
groups = load(root/'results/groups.csv')
summary = load(root/'results/summary.csv')
if [r['scenario'] for r in summary] != ['original', 'mapped']:
    raise ValueError('Unexpected scenarios')
for row in summary:
    scenario = row['scenario']
    labels = [r['sport'].strip() for r in source for _ in range(int(r['appearances']))]
    counts = Counter(rules.get(k, k) if scenario == 'mapped' else k for k in labels)
    n = len(labels)
    detail = [r for r in groups if r['scenario'] == scenario]
    if len(detail) != len(counts) or {r['label'] for r in detail} != set(counts):
        raise ValueError('Group mismatch')
    for r in detail:
        check(r['appearances'], counts[r['label']])
        check(r['share'], Fraction(counts[r['label']], n))
    check(row['appearances'], n)
    check(row['labels'], len(counts))
    check(row['top_three_share'], Fraction(sum(v for _, v in counts.most_common(3)), n))
    check(row['concentration'], Fraction(sum(v*v for v in counts.values()), n*n))
    print(scenario, len(counts), n)
