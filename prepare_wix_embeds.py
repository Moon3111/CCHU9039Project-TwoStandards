#!/usr/bin/env python3
"""Create paste-ready HTML embeds for Wix Studio Embed Code elements."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
OUT = ROOT / "wix-embeds"

# Matches the original site's page URLs
BASE = "https://slop-sheets.wixstudio.com/two-standards"
LINK_MAP = {
    "index.html": f"{BASE}",
    "first-impressions.html": f"{BASE}/first-impressions",
    "quiz.html": f"{BASE}/quiz",
    "laws-and-ngos.html": f"{BASE}/laws-and-ngos",
    "myths.html": f"{BASE}/myths",
    "two-standards.html": f"{BASE}/two-standards",
    "voices.html": f"{BASE}/forum",
    "sex-work-qa.html": f"{BASE}/voices",
    "sources.html": f"{BASE}/sources",
}

# Raw embed filenames -> output names shown in the guide
PAGES = [
    ("home.html", "01-home.html"),
    ("first-impressions.html", "02-first-impressions.html"),
    ("quiz.html", "03-quiz.html"),
    ("laws-and-ngos.html", "04-laws-and-ngos.html"),
    ("myths.html", "05-myths.html"),
    ("two-standards.html", "06-two-standards.html"),
    ("voices.html", "07-voices.html"),
    ("sex-work-qa.html", "08-sex-work-qa.html"),
    ("sources.html", "09-sources.html"),
]

CTA_SCRIPT = """
<script>
  // Ensures top-level navigation works inside Wix Studio sandboxed iframes
  document.querySelectorAll('a.cta').forEach(function(link) {
    if (link.getAttribute('target') === '_blank') return;
    link.addEventListener('click', function(e) {
      var url = this.getAttribute('href');
      if (!url) return;
      e.preventDefault();
      try {
        window.top.location.href = url;
      } catch (err) {
        window.open(url, '_top');
      }
    });
  });
</script>
"""


def ensure_wix_links(html: str) -> str:
    out = html
    # If a local rebuild rewrote links, restore absolute Wix URLs
    for local, remote in sorted(LINK_MAP.items(), key=lambda kv: -len(kv[0])):
        out = out.replace(f'href="{local}"', f'href="{remote}"')
        out = out.replace(f"href='{local}'", f"href='{remote}'")
    # Prefer target=_top for in-site CTAs that are absolute Wix links
    # (leave external _blank alone)
    return out


def ensure_cta_script(html: str) -> str:
    if "window.top.location" in html:
        return html
    if "</body>" in html:
        return html.replace("</body>", CTA_SCRIPT + "\n</body>")
    return html + CTA_SCRIPT


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for src_name, out_name in PAGES:
        src = RAW / src_name
        if not src.exists():
            print(f"MISSING {src}")
            continue
        html = src.read_text(encoding="utf-8", errors="replace")
        html = ensure_wix_links(html)
        html = ensure_cta_script(html)
        dest = OUT / out_name
        dest.write_text(html, encoding="utf-8")
        print(f"wrote {out_name} ({len(html)} chars)")
    print(f"DONE -> {OUT}")


if __name__ == "__main__":
    main()
