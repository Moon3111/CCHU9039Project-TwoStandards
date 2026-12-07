# Put this site into Wix Studio

The original site was built as **Wix shell (header / menu / footer) + one HTML embed per page**.  
Use the same pattern. Paste-ready files are in `wix-embeds/`.

## Before you start

1. Open [Wix Studio](https://www.wix.com/studio) and sign in.
2. Open the existing site **two-standards** (or create a new Studio site).
3. Keep this folder open so you can copy from `wix-embeds/`.

## Site shell (do once)

### Header
1. Logo: upload `assets/logo.svg` (or keep the existing two-circle logo).
2. Site name text: **One Industry, Two Standards** (serif / Playfair if available).
3. Menu pages (exact order):

| Menu label       | Page URL slug        | Embed file                      |
|------------------|----------------------|---------------------------------|
| Home             | `/` or `/two-standards` | `01-home.html`               |
| First Impressions| `/first-impressions` | `02-first-impressions.html`     |
| Quiz             | `/quiz`              | `03-quiz.html`                  |
| Laws & NGOs      | `/laws-and-ngos`     | `04-laws-and-ngos.html`         |
| Myths            | `/myths`             | `05-myths.html`                 |
| Two Standards    | `/two-standards`     | `06-two-standards.html`         |
| Voices           | `/forum`             | `07-voices.html`                |
| Sex Work Q&A     | `/voices`            | `08-sex-work-qa.html`           |
| Sources          | `/sources`           | `09-sources.html`               |

### Footer (site-wide)
- **Sex work: One Industry, Two Standards**
- A CCHU9039 Sexuality and Culture project at The University of Hong Kong.
- Made by Chan Hoi Kay Charlene, So Yee Yat Zoe, Lee Sum Wun, Ni Zihui, Ng Hei Yin, and Tong Lai Ho.
- Link: Sources

### Optional home decorations
- Add `assets/figure-woman.svg` and `assets/figure-pair.svg` as Vector / Image elements beside the home embed (margins only).

## Per page (repeat for all 9)

1. Open the page in Studio.
2. **Add Elements → Embed & Social → Embed Code**.
3. Choose **Code** (not “Embed a site”).
4. Open the matching file in `wix-embeds/`, **Select All → Copy**.
5. Paste into **Enter Code → Apply**.
6. Stretch the embed to roughly **full content width** and tall enough that nothing clips (start ~1600×1800–2200; Quiz and Sources need more height).
7. Set page background to white; the cream color lives inside the embed.
8. Preview the page, then move to the next.

### Heights (starting points)

| Page              | Suggested embed height |
|-------------------|------------------------|
| Home              | 2000                   |
| First Impressions | 1400                   |
| Quiz              | 3200                   |
| Laws & NGOs       | 1800                   |
| Myths             | 2200                   |
| Two Standards     | 1800                   |
| Voices            | 1600                   |
| Sex Work Q&A      | 2200                   |
| Sources           | 2200                   |

## Checks after pasting

- [ ] Menu links open the correct pages (not blank).
- [ ] Burgundy **CTA buttons** inside embeds navigate the whole site (not only the iframe).
- [ ] Quiz answers reveal on click.
- [ ] Myths spectrum buttons work.
- [ ] Mentimeter loads on First Impressions (or “Open Mentimeter” works).
- [ ] Voices Google Form loads (or fallback link works).
- [ ] Mobile breakpoint: embed is full width; no sideways scroll.

## Limits to know

- Embeds run in a **sandbox**. That is why CTA links use `window.top.location` in the embed scripts.
- Do **not** split CSS/JS into separate Wix files for these pages — keep each embed self-contained (as in `wix-embeds/`).
- Mentimeter + Google Form are third-party iframes; if they are blocked, the fallback links still work.
- Wix free sites show the “Built on Wix Studio” bar; that is normal.

## Regenerate embeds

If you edit `raw/*.html` later:

```bash
python prepare_wix_embeds.py
```
