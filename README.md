# Bacanas — new website (bacanas.co.uk)

Static build of the new Bacanas site, recreated from the design handoff
(`Bacanas Home v2` prototype + Modernist design system). Ink-and-cream,
type-led, editorial. **No red anywhere** — the design system's accent was
deliberately removed for this brand.

**Live preview:** GitHub Pages (see repo settings → Pages).

## What this build is

A high-fidelity, reviewable implementation of the approved design:

- **Home** — pixel-faithful to `Bacanas Home v2.dc.html` (announcement bar,
  sticky nav, masthead hero with margin rail, 42s marquee, product ledger,
  full-bleed photo, founder block, sourcing, reviews placeholders,
  find us / trade, newsletter, footer).
- **Shop, 4 product pages, Our Story, Recipes (+3 launch posts with
  schema.org/Recipe markup), Wholesale, Contact, Boutique** — the full
  8-page architecture, applying the same system.
- **Working basket flow** — add to basket, drawer with quantity steppers,
  free-delivery progress rule (£30 threshold), newsletter-issued 10% code
  (`PRIMERJAR10`), checkout and confirmation. All client-side
  (localStorage), clearly labelled **test mode** — no payment is taken.

## What this build is not

This is the **review build**, not the production platform. Per the strategy
doc, production is **Shopify** (subscriptions, reviews, gift cards, real
checkout, 301s from the old WordPress URLs). Everything here ports directly:
the CSS tokens become the theme, sections map to Liquid sections, the ledger
row becomes a snippet. Specifically deferred to Shopify:

- Real payments, delivery rates, discount codes and order emails.
- The wholesale form actually emailing the line sheet (terms are currently
  revealed client-side, which is fine for review but not for production).
- Review collection (Judge.me or Shopify Reviews) — placeholders stay
  visibly labelled until real reviews exist. Never ship invented reviews.
- The "Find us in person" rows as a CMS collection Betsabe can edit.
- 301 redirects: old WordPress URLs → new pages; `/distributors` and
  `/our-stockists` → `/wholesale`.

## Outstanding content (visibly labelled placeholders in the build)

- Betsabe portrait (full height, hands or jar in frame) — home + story.
- Isle of Wight garlic photograph — sourcing.
- Rosario family photo, if one exists — story.
- Recipe photography — all three posts.
- Reviews ×3 — collect at launch.
- Confirmed markets/stockists beyond Tring Farmers' Market.
- Boutique SKUs (14 mates & accessories, 23 home & living, 9 boutique) —
  to migrate from the current site.
- Full label declarations, allergens and nutrition panels — from the packs.
- Live WhatsApp number — contact page.
- Vector logo artwork from Betsabe (current marks are raster cuts from a
  low-res JPEG).

## Repo shape

```
index.html …            16 flat pages (no build step needed to host)
css/site.css            design tokens + components (ported from _ds/styles.css)
js/site.js              products, basket, drawer, newsletter code
assets/                 photography, brand marks, badges
_build/                 partials + generators used to assemble the pages
                        (edit _build/pages/* + parts, re-run the sed loop)
```

To rebuild pages after editing `_build/`:

```bash
cd bacanas-site
python3 _build/gen_products.py && python3 _build/gen_recipes.py
for f in _build/pages/*.html; do
  sed -e '/<!--NAV-->/r _build/parts/nav.part' -e '/<!--NAV-->/d' \
      -e '/<!--FOOT-->/r _build/parts/foot.part' -e '/<!--FOOT-->/d' \
      "$f" > "$(basename "$f")"
done
```

(index.html is authored directly; the nav/footer partials are extracted from it.)

## Content rules honoured

- Always "Argentine", never "South American-style".
- £6.95 held throughout (client decision).
- No invented reviews, stockists, ingredients or claims — everything
  unverified is a labelled placeholder.
- Product names as printed: Chimi Churri, Chilli Churri.
