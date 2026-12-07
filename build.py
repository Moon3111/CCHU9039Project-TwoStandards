#!/usr/bin/env python3
"""Build a local static copy of the Two Standards site from downloaded embeds."""
from __future__ import annotations

import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
ASSETS = ROOT / "assets"
OUT = ROOT

PAGES = [
    ("home", "index.html", "Home", "Sex work: One Industry, Two Standards"),
    ("first-impressions", "first-impressions.html", "First Impressions", "First Impressions | One Industry, Two Standards"),
    ("quiz", "quiz.html", "Quiz", "Quiz | One Industry, Two Standards"),
    ("laws-and-ngos", "laws-and-ngos.html", "Laws & NGOs", "Laws and NGOs | One Industry, Two Standards"),
    ("myths", "myths.html", "Myths", "Myths | One Industry, Two Standards"),
    ("two-standards", "two-standards.html", "Two Standards", "Two Standards | One Industry, Two Standards"),
    ("voices", "voices.html", "Voices", "Voices | One Industry, Two Standards"),
    ("sex-work-qa", "sex-work-qa.html", "Sex Work Q&A", "Sex Work Q&A | One Industry, Two Standards"),
    ("sources", "sources.html", "Sources", "Sources | One Industry, Two Standards"),
]

LINK_MAP = {
    "https://slop-sheets.wixstudio.com/two-standards/first-impressions": "first-impressions.html",
    "https://slop-sheets.wixstudio.com/two-standards/quiz": "quiz.html",
    "https://slop-sheets.wixstudio.com/two-standards/laws-and-ngos": "laws-and-ngos.html",
    "https://slop-sheets.wixstudio.com/two-standards/myths": "myths.html",
    "https://slop-sheets.wixstudio.com/two-standards/two-standards": "two-standards.html",
    "https://slop-sheets.wixstudio.com/two-standards/forum": "voices.html",
    "https://slop-sheets.wixstudio.com/two-standards/voices": "sex-work-qa.html",
    "https://slop-sheets.wixstudio.com/two-standards/sources": "sources.html",
    "https://slop-sheets.wixstudio.com/two-standards": "index.html",
}

SHAPES = {
    "logo-circles.svg": "https://static.wixstatic.com/shapes/001e97_bafa55e86d4445c5b12733608e4c7643.svg",
    "figure-woman.svg": "https://static.wixstatic.com/shapes/11062b_5c6b8d74ccf74eb4b446b98090ff7355.svg",
    "figure-pair.svg": "https://static.wixstatic.com/shapes/11062b_7197a6c502d443848d03a1b4dfa722f5.svg",
    "figure-extra.svg": "https://static.wixstatic.com/shapes/1d3a0b_97d72ad4c8dc4903bfb02b2baa7763ae.svg",
}

SITE_CSS = r"""
:root {
  --cream: #F6F1E8;
  --ink: #1A1A1A;
  --burgundy: #6B1D2A;
  --navy: #1C2A4A;
  --gold: #C4A35A;
  --blush: #E8D5C4;
  --white: #fff;
  --header-h: 88px;
}
*, *::before, *::after { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--white);
  color: var(--ink);
  font-family: Inter, Helvetica, Arial, sans-serif;
  line-height: 1.65;
}
a { color: var(--burgundy); }
.site-header {
  position: sticky;
  top: 0;
  z-index: 100;
  background: rgba(255,255,255,0.96);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid rgba(0,0,0,0.06);
}
.header-inner {
  max-width: 1280px;
  margin: 0 auto;
  padding: 16px 28px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
}
.brand {
  display: flex;
  align-items: center;
  gap: 12px;
  text-decoration: none;
  color: var(--ink);
  flex-shrink: 0;
}
.brand-logo {
  width: 44px;
  height: 30px;
  display: block;
}
.brand-logo svg { width: 100%; height: 100%; display: block; }
.brand-text {
  font-family: "Playfair Display", Georgia, serif;
  font-size: 0.95rem;
  line-height: 1.2;
  font-weight: 600;
}
.nav {
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-end;
  gap: 6px 16px;
  list-style: none;
  margin: 0;
  padding: 0;
}
.nav a {
  text-decoration: none;
  color: #222;
  font-size: 0.82rem;
  font-weight: 400;
  padding: 2px 0;
  border-bottom: 1px solid transparent;
}
.nav a:hover { border-bottom-color: #999; }
.nav a[aria-current="page"] {
  border-bottom-color: #111;
  font-weight: 500;
}
.nav-toggle {
  display: none;
  background: none;
  border: 1px solid #ccc;
  padding: 8px 12px;
  font: inherit;
  cursor: pointer;
}
.site-main {
  position: relative;
  background: var(--cream);
  min-height: 60vh;
  overflow: hidden;
}
.site-main > .wrap {
  position: relative;
  z-index: 1;
}
.deco {
  position: absolute;
  pointer-events: none;
  opacity: 0.92;
  z-index: 0;
}
.deco-left {
  left: max(8px, calc(50% - 720px));
  top: 140px;
  width: min(240px, 16vw);
}
.deco-right {
  right: max(8px, calc(50% - 700px));
  bottom: 120px;
  width: min(180px, 13vw);
}
@media (max-width: 1200px) {
  .deco { opacity: 0.35; }
}
.site-footer {
  background: #fff;
  border-top: 1px solid rgba(0,0,0,0.06);
  padding: 36px 28px 48px;
  text-align: center;
}
.site-footer p {
  margin: 0 0 8px;
  color: #333;
  font-size: 0.95rem;
}
.site-footer .title {
  font-family: "Playfair Display", Georgia, serif;
  font-size: 1.05rem;
  font-weight: 600;
  color: var(--navy);
}
.site-footer a { color: var(--burgundy); }
@media (max-width: 900px) {
  .header-inner { flex-wrap: wrap; }
  .nav-toggle { display: inline-block; margin-left: auto; }
  .nav {
    display: none;
    width: 100%;
    flex-direction: column;
    gap: 10px;
    padding-top: 8px;
  }
  .nav.open { display: flex; }
  .deco { display: none; }
}
"""

SITE_JS = r"""
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.querySelector('.nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  // Keep CTA top-level navigation working if pages are opened from file://
  document.querySelectorAll('a.cta').forEach(function (link) {
    if (link.getAttribute('target') === '_blank') return;
    link.addEventListener('click', function (e) {
      var url = this.getAttribute('href');
      if (!url || url.startsWith('http')) return;
      // local relative links: let browser handle normally
    });
  });
})();
"""

LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="23 48.667 155.017 103.333" role="img" aria-label="One Industry, Two Standards">
  <path fill="#000002" d="M23 100.334c0-28.535 23.132-51.667 51.667-51.667 28.534 0 51.666 23.132 51.666 51.667S103.201 152 74.667 152C46.132 152 23 128.869 23 100.334Z"/>
  <path fill="#000002" d="M126.333 48.667a51.666 51.666 0 1 1 0 103.333V48.667Z"/>
</svg>"""


def download_shapes() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "logo.svg").write_text(LOGO_SVG, encoding="utf-8")
    for name, url in SHAPES.items():
        dest = ASSETS / name
        if dest.exists() and dest.stat().st_size > 100:
            print(f"  keep {name}")
            continue
        try:
            print(f"  fetch {name}")
            with urllib.request.urlopen(url, timeout=60) as resp:
                dest.write_bytes(resp.read())
        except Exception as exc:
            print(f"  FAIL {name}: {exc}")


def extract_style_and_body(html: str) -> tuple[str, str, str]:
    style_m = re.search(r"<style>(.*?)</style>", html, flags=re.S | re.I)
    body_m = re.search(r"<body[^>]*>(.*?)</body>", html, flags=re.S | re.I)
    style = style_m.group(1).strip() if style_m else ""
    # Drop Google font import from per-page style; load once in head
    style = re.sub(r'@import url\("[^"]+"\);\s*', "", style)
    # Scope body-level rules to main content so header/footer stay white
    style = style.replace("html,body{", ".site-main{")
    style = style.replace("body{", ".site-main{")
    body = body_m.group(1).strip() if body_m else html
    # Pull scripts out of body so we can place them once at the end
    scripts = re.findall(r"<script>(.*?)</script>", body, flags=re.S | re.I)
    body = re.sub(r"<script>.*?</script>", "", body, flags=re.S | re.I).strip()
    script = "\n".join(s.strip() for s in scripts if s.strip())
    # Drop Wix iframe top-navigation helpers; keep real interaction logic
    if "window.top.location" in script:
        parts = [p for p in re.split(r"\n\s*\n", script) if "window.top.location" not in p]
        # If everything was CTA-only, clear; otherwise keep non-CTA chunks
        if any("button.opt" in p or "querySelectorAll('.q')" in p or "form-frame" in p for p in [script]):
            # Keep full script but neutralize top redirects for local relative links
            script = script.replace("window.top.location.href = url;", "window.location.href = url;")
        else:
            script = "\n\n".join(parts).strip()
    return style, body, script


def rewrite_links(text: str) -> str:
    out = text
    # Longer URLs first
    for src, dest in sorted(LINK_MAP.items(), key=lambda kv: -len(kv[0])):
        out = out.replace(src, dest)
    # Remove target="_top" so local pages stay in place
    out = out.replace(' target="_top"', "")
    out = out.replace(" target='_top'", "")
    # Internal pages should not open in a new tab
    local_files = {filename for _, filename, _, _ in PAGES}

    def strip_blank_for_local(match: re.Match[str]) -> str:
        tag = match.group(0)
        href_m = re.search(r'href=["\']([^"\']+)["\']', tag)
        if not href_m:
            return tag
        href = href_m.group(1)
        if href in local_files or href.startswith("#"):
            tag = re.sub(r'\s+target=["\']_blank["\']', "", tag)
        return tag

    out = re.sub(r"<a\b[^>]*>", strip_blank_for_local, out, flags=re.I)
    return out


def nav_html(current: str) -> str:
    items = []
    for slug, filename, label, _title in PAGES:
        href = filename
        current_attr = ' aria-current="page"' if slug == current else ""
        items.append(f'<li><a href="{href}"{current_attr}>{label}</a></li>')
    return "\n          ".join(items)


def build_page(slug: str, filename: str, label: str, title: str, content_css: str) -> None:
    raw_path = RAW / f"{slug}.html"
    if not raw_path.exists():
        print(f"MISSING {raw_path}")
        return
    raw_html = raw_path.read_text(encoding="utf-8", errors="replace")
    style, body, script = extract_style_and_body(raw_html)
    body = rewrite_links(body)
    script = rewrite_links(script)

    # Strip embed script that forces top navigation; keep quiz/interaction scripts
    if "window.top.location" in script and "opt" not in script and "quiz" not in script.lower():
        # Keep only if page has interactive quiz logic beyond CTA redirect
        if "querySelectorAll('a.cta')" in script and "opt" not in script:
            script = ""

    deco = ""
    if slug == "home":
        deco = """
    <img class="deco deco-left" src="assets/figure-woman.svg" alt="" aria-hidden="true">
    <img class="deco deco-right" src="assets/figure-pair.svg" alt="" aria-hidden="true">
"""

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
<style>
{content_css}
{style}
</style>
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="index.html">
      <span class="brand-logo">{LOGO_SVG}</span>
      <span class="brand-text">One Industry,<br>Two Standards</span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <ul class="nav" id="site-nav">
          {nav_html(slug)}
    </ul>
  </div>
</header>

<main class="site-main">
{deco}
{body}
</main>

<footer class="site-footer">
  <p class="title">Sex work: One Industry, Two Standards</p>
  <p>A CCHU9039 Sexuality and Culture project at The University of Hong Kong.</p>
  <p>Made by Chan Hoi Kay Charlene, So Yee Yat Zoe, Lee Sum Wun, Ni Zihui, Ng Hei Yin, and Tong Lai Ho.</p>
  <p><a href="sources.html">Sources</a></p>
</footer>

<script src="js/site.js"></script>
{"<script>" + script + "</script>" if script else ""}
</body>
</html>
"""
    out_path = OUT / filename
    out_path.write_text(page, encoding="utf-8")
    print(f"wrote {filename}")


def main() -> None:
    print("Downloading shapes...")
    download_shapes()

    css_dir = OUT / "css"
    js_dir = OUT / "js"
    css_dir.mkdir(exist_ok=True)
    js_dir.mkdir(exist_ok=True)
    (css_dir / "site.css").write_text(SITE_CSS, encoding="utf-8")
    (js_dir / "site.js").write_text(SITE_JS, encoding="utf-8")

    # Shared content CSS extracted once from home (same design system across embeds)
    home_html = (RAW / "home.html").read_text(encoding="utf-8", errors="replace")
    content_css, _, _ = extract_style_and_body(home_html)
    # Keep variables/base from content CSS; page-specific styles still appended per page
    # To avoid duplication of identical rules, pages get both. That's fine for static copy.

    for slug, filename, label, title in PAGES:
        build_page(slug, filename, label, title, "")

    print("DONE")


if __name__ == "__main__":
    main()
