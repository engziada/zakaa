"""Add social profile links to the footer and sameAs to Organization schema. Idempotent."""
import json, re, sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
SOCIALS = [
    ("YouTube", "https://www.youtube.com/@ZAKAA-AI-Net"),
    ("TikTok", "https://www.tiktok.com/@zakaa.tech"),
    ("Instagram", "https://www.instagram.com/zakaa.ai.net2026/"),
    ("LinkedIn", "https://www.linkedin.com/in/muhammad-ziada-ba6a75450"),
]
LINKS = "".join(
    f'<a class="text-link social-link" href="{u}" rel="me noopener" target="_blank">{n}</a>'
    for n, u in SOCIALS
)
URLS = [u for _, u in SOCIALS]
MARK = 'social-link'

def patch_footer(s):
    if MARK in s:
        return s, False
    if '</div><p>© ' not in s:
        return s, False
    return s.replace('</div><p>© ', LINKS + '</div><p>© ', 1), True

def add_same_as(node):
    changed = False
    if isinstance(node, dict):
        t = node.get("@type")
        types = t if isinstance(t, list) else [t]
        if "Organization" in types:
            cur = node.get("sameAs") or []
            if isinstance(cur, str):
                cur = [cur]
            for u in URLS:
                if u not in cur:
                    cur.append(u)
            if node.get("sameAs") != cur:
                node["sameAs"] = cur
                changed = True
        for v in node.values():
            changed = add_same_as(v) or changed
    elif isinstance(node, list):
        for v in node:
            changed = add_same_as(v) or changed
    return changed

def patch_schema(s):
    def repl(m):
        raw = m.group(1)
        try:
            data = json.loads(raw)
        except Exception:
            return m.group(0)
        if not add_same_as(data):
            return m.group(0)
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>"
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', repl, s, flags=re.S)

files = sorted(p for p in R.glob("*.html")) + sorted(p for p in R.glob("ar/*.html")) + sorted(p for p in R.glob("en/*.html"))
foot = sch = 0
for p in files:
    if p.name.startswith("index_old") or p.name.startswith("zakaa-portfolio"):
        continue
    s = orig = p.read_text(encoding="utf-8")
    s, f = patch_footer(s)
    s2 = patch_schema(s)
    if s2 != orig:
        p.write_text(s2, encoding="utf-8")
    foot += 1 if f else 0
    sch += 1 if s2 != s or s != orig else 0
print(f"files scanned={len(files)} footers_patched={foot} schema_files_changed={sch}")
