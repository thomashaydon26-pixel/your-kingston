"""Lists every Belleville leftover in the new city's site. Run it before every release until it prints "Nothing left".
Usage: python scripts/leftovers.py [path to the site's folder, default: this project]      Exits with 1 while anything is left, so it can stop a release."""
import re, sys
from pathlib import Path
root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
LOOK = [('PLACEHOLDER, must be replaced', r'city-worker|city-domain\\?\.example|owner/city-repo'),
        ('Belleville', r'belleville|bellevilleps|bellevillesens'), ('the region', r'quinte|loyalist college|loyalistcollege|triboard|tri-board|elexicon|thurlow|cannifton|trenton'),
        ('a local phone number', r'\b613[- .)]'), ('a Belleville map spot', r'-?77\.(?:3|4)\d+|\b44\.1\d+'), ('a Belleville data feed', r'mdb-1858|items/on-3\b|onrm32|metrolinx\.tmix')]
OK = []      # words that are right for the new city too, for example '613' if it shares the area code. Write the reason beside each one.
n = 0
for f in sorted(root.rglob('*')):
    if not f.is_file() or f.suffix in ('.png', '.jpg', '.ico') or {'node_modules', '.git'} & set(f.parts) or f.name.startswith('leaflet') or f.name == 'leftovers.py': continue
    try: s = f.read_text()
    except UnicodeDecodeError: continue
    for name, pat in LOOK:
        H = [m for m in re.finditer(pat, s, re.I) if not any(o.lower() in m[0].lower() for o in OK)]
        if H:
            n += len(H); L = sorted({s.count('\n', 0, m.start()) + 1 for m in H}); print(f'{f.relative_to(root)}: {len(H)} x {name}, line{"s" if len(L) > 1 else ""} {", ".join(map(str, L[:14]))}{" and more" if len(L) > 14 else ""}')
print('Nothing left' if not n else f'\n{n} leftovers. Do not go live yet.'); sys.exit(bool(n))
