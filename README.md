# Bacanas — new website (bacanas.co.uk)

Static build of the new Bacanas site. Warm artisan deli direction on a white
ground: DM Sans throughout, colour carried by the product photography, a deep
green story panel and terracotta calls to action.

**Live preview:** https://im-astral-cr.github.io/bacanas-site/
Passphrase `betsy22` on entry (homepage only, see "Gate" below).

## Design direction

Redesigned from the original ink-and-cream handoff after review. The design
chosen was the "A1 Clean" comp, which this site now is; the six exploration
comps have been deleted and live only in git history (see the commits of
16 Aug 2026 if one is ever needed again).

Tokens live at the top of `css/site.css`. Swapping the type system is a
two-line change there (`--font` plus the Google Fonts import).

## What this build is

- **16 pages**: home, shop, 4 product pages, our story, recipes hub plus 3
  launch posts (schema.org/Recipe), wholesale, contact, boutique, checkout,
  confirmation, and the preview gate.
- **Working basket flow**: add to basket, slide-in drawer with quantity
  steppers, free-delivery progress against £30, newsletter code
  (`PRIMERJAR10`, 10% off), checkout and confirmation. Client-side only
  (localStorage), labelled **test mode**, no payment is taken.

## What this build is not

The review build, not the production platform. Per the strategy doc,
production is **Shopify**. Deferred to that build:

- Real payments, delivery rates, discount codes and order emails.
- The wholesale form actually emailing the line sheet (terms currently
  reveal client-side, fine for review, not for production).
- Review collection (Judge.me or Shopify Reviews). Placeholders stay
  visibly labelled until real reviews exist. Never ship invented reviews.
- "Find us in person" rows as a CMS collection Betsabe can edit.
- 301 redirects: old WordPress URLs to new pages, `/distributors` and
  `/our-stockists` to `/wholesale`.

## Outstanding content (visibly labelled in the build)

- Betsabe portrait (full height, hands or jar in frame): home and story.
- Isle of Wight garlic photograph: sourcing.
- Rosario family photo, if one exists: story.
- Recipe photography: all three posts.
- Reviews ×3: collect at launch.
- Confirmed markets and stockists beyond Tring Farmers' Market.
- Boutique SKUs (14 mates and accessories, 23 home and living, 9 boutique).
- Full label declarations, allergens and nutrition panels, from the packs.
- Live WhatsApp number: contact page.
- Vector logo artwork from Betsabe (current marks are raster cuts from a
  low-res JPEG).

## Gate

`gate.html` asks for a passphrase and stores a SHA-256 hash in
sessionStorage. Only `index.html` carries the check, so entry is gated but
inner pages are directly reachable. This is deterrence for a shared review
link, not security: the repo is public. Remove at launch by deleting
`gate.html` and the one script line at the top of `index.html`.

## Repo shape

```
index.html …            16 flat pages, no build step needed to host
css/site.css            tokens and components
js/site.js              products, basket, drawer, newsletter
assets/                 photography, brand marks, badges
_build/pages/           page sources (with <!--NAV--> / <!--FOOT--> markers)
_build/parts/           shared nav and footer
_build/gen_*.py         product and recipe page generators
```

Rebuild after editing anything in `_build/`:

```bash
cd bacanas-site && python3 _build/gen_products.py && python3 _build/gen_recipes.py && for f in _build/pages/*.html; do sed -e '/<!--NAV-->/r _build/parts/nav.part' -e '/<!--NAV-->/d' -e '/<!--FOOT-->/r _build/parts/foot.part' -e '/<!--FOOT-->/d' "$f" > "$(basename "$f")"; done
```

## House style

- Always "Argentine", never "South American-style".
- £6.95 held throughout (client decision).
- **No em dashes** anywhere in copy: colon, comma or parentheses instead.
- No invented reviews, stockists, ingredients or claims. Anything
  unverified is a labelled placeholder.
- Product names as printed: Chimi Churri, Chilli Churri.
