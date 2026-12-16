"""Show counts for each destination label before and after regrouping."""
import csv
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent
with (root/'aliases.csv').open(encoding='utf-8') as stream:
    targets = sorted({r['target'].strip() for r in csv.DictReader(stream)})
with (root/'results/groups.csv').open(encoding='utf-8') as stream:
    counts = {(r['scenario'], r['label']): int(r['appearances']) for r in csv.DictReader(stream)}
targets.sort(key=lambda label: -counts['mapped', label])
height = 100 + 72*len(targets)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {height}">',
       '<title>Ranking appearances for the destination labels</title>',
       '<rect width="100%" height="100%" fill="#f7fafc"/>',
       '<g font-family="sans-serif" font-size="15" fill="#18364a">',
       '<text x="26" y="32" font-size="21">Appearances by destination label</text>',
       '<text x="26" y="61" fill="#475f7e">Original label</text>',
       '<text x="185" y="61" fill="#007163">After grouping</text>']
scale = 460 / max(counts.values())
for i, label in enumerate(targets):
    y = 90 + 72*i
    svg.append(f'<text x="168" y="{y+23}" text-anchor="end">{escape(label)}</text>')
    for j, (scenario, colour) in enumerate([('original', '#475f7e'), ('mapped', '#007163')]):
        n = counts[scenario, label]
        width = scale*n
        top = y + 23*j
        svg.append(f'<rect x="185" y="{top}" width="{width}" height="17" fill="{colour}"/>')
        svg.append(f'<text x="{193+width}" y="{top+14}">{n}</text>')
svg.append('</g></svg>')
(root/'results/groups.svg').write_text(chr(10).join(svg), encoding='utf-8')
