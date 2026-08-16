#!/usr/bin/env python3
"""Generate the four product pages from one template."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent

PRODUCTS = [
    {
        "slug": "chimi-churri",
        "title": "Chimi Churri",
        "label_line": "Premium Argentine Sauce",
        "price": "£6.95",
        "img": "assets/jar-chimichurri.jpg",
        "alt": "Chimi Churri jar on slate with parsley, garlic and Patagonian salt",
        "spec": "190ml · Medium · Great Taste 2021",
        "desc": "The original family recipe, exactly as it is made for Betsabe's own table. Parsley, oregano, garlic, chilli and Patagonian sea salt, cut by hand and jarred in small batches in Hertfordshire. This is the jar that won a Great Taste star in 2021, blind-tasted by chefs, buyers and food writers.",
        "ingredients": "Parsley, oregano, garlic (Isle of Wight), chilli and Patagonian sea salt are named on the label.",
        "award": True,
    },
    {
        "slug": "chilli-churri",
        "title": "Chilli Churri",
        "label_line": "Premium Argentine Hot Sauce",
        "price": "£6.95",
        "img": "assets/jar-chillichurri.jpg",
        "alt": "Chilli Churri jar on slate with chillies and garlic",
        "spec": "190ml · Hot · Argentine hot sauce",
        "desc": "The same family recipe with the heat turned up. Everything that makes the original what it is (the hand-cut garlic, the Patagonian salt, the herbs in front) with more chilli behind it. For steak, eggs and anything that has been anywhere near a grill.",
        "ingredients": "Parsley, oregano, garlic (Isle of Wight), chilli and Patagonian sea salt are named on the label.",
        "award": False,
    },
    {
        "slug": "aubergines-escabeche",
        "title": "Aubergines Escabeche",
        "label_line": "Argentine Delicatessen",
        "price": "£5.50",
        "img": "assets/jar-aubergines.png",
        "alt": "Aubergines Escabeche jar",
        "spec": "Delicatessen · Ready to serve",
        "desc": "Slow-marinated aubergines, ready to serve straight from the jar. In Argentina this is a picada staple: put it out with cheese, cured meat and bread, and let people help themselves.",
        "ingredients": "Aubergines, marinated the traditional way.",
        "award": False,
    },
    {
        "slug": "gift-box",
        "title": "Chimi + Chilli Gift Box",
        "label_line": "Two jars, boxed",
        "price": "£19.95",
        "img": "assets/jar-pair.jpg",
        "alt": "Chimi Churri and Chilli Churri jars together on slate",
        "spec": "Two jars · 190ml · Gift boxed",
        "desc": "Both sauces, the Great Taste original and the hot one, boxed together. The present for the person who cooks over fire, or the household that argues about heat.",
        "ingredients": "Contains one jar each of Chimi Churri and Chilli Churri. Ingredients as per each jar.",
        "award": False,
    },
]

CROSS = {
    "chimi-churri": ("The gift box", "Both sauces, boxed. The present for the person who cooks over fire.", "product-gift-box.html", "See the gift box, £19.95"),
    "chilli-churri": ("The gift box", "Both sauces, boxed. One for the table, one for the brave.", "product-gift-box.html", "See the gift box, £19.95"),
    "aubergines-escabeche": ("Chimi Churri", "The Great Taste original. The escabeche's natural partner on a picada board.", "product-chimi-churri.html", "See Chimi Churri, £6.95"),
    "gift-box": ("Aubergines Escabeche", "Add the picada staple and the hamper builds itself.", "product-aubergines-escabeche.html", "See the escabeche, £5.50"),
}

AWARD_BLOCK = """<div class="pdp-award">
        <img src="assets/great-taste.jpeg" alt="Great Taste 2021 one star">
        <span style="font-size:14.5px; line-height:1.6; color:var(--soft); max-width:34ch;">Great Taste 2021, judged blind by the Guild of Fine Food.</span>
      </div>"""

TEMPLATE = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Bacanas</title>
<meta name="description" content="{label_line}. {spec}. Made in small batches in Hertfordshire from Betsabe's family recipe.">
<link rel="icon" type="image/png" href="assets/mark-ink.png">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<!--NAV-->

<main class="wrap">
  <div class="pdp">
    <div class="pdp-photo">
      <img src="{img}" alt="{alt}">
    </div>
    <div>
      <div class="kicker">{label_line}</div>
      <h1>{title}</h1>
      <div class="meta" style="margin-bottom:20px;">{spec}</div>
      <div class="price-big">{price}</div>
      <p class="body-copy" style="max-width:52ch; margin-bottom:30px;">{desc}</p>
      <div style="display:flex; gap:12px; flex-wrap:wrap;">
        <button type="button" class="btn btn-terra" onclick="addToBasket('{slug}')">Add to basket, {price}</button>
        <a class="btn btn-ghost" href="shop.html">All products</a>
      </div>
      <p style="font-size:13.5px; color:var(--softer); margin-top:16px;">Free UK delivery over £30 · Dispatched within two working days</p>
      {award_block}
    </div>
  </div>

  <section style="padding-bottom:84px;">
    <div class="spec-grid">
      <div class="spec-card">
        <h3>Ingredients</h3>
        <p>{ingredients}</p>
        <div class="ph" style="height:72px; margin-top:14px;">Full label declaration, to add from the pack</div>
      </div>
      <div class="spec-card">
        <h3>Allergens &amp; nutrition</h3>
        <p>Stated exactly as printed on the label, nothing more and nothing less.</p>
        <div class="ph" style="height:72px; margin-top:14px;">Allergen &amp; nutrition panel, to add from the pack</div>
      </div>
      <div class="spec-card">
        <h3>How to use it</h3>
        <p>Over anything from the asado. Spooned onto steak as it rests. Stirred through eggs. Tossed with roast vegetables and potatoes. See the <a class="link-terra" href="recipes.html">recipes</a>.</p>
      </div>
    </div>
  </section>

  <section style="padding-bottom:84px;">
    <div class="split-panel">
      <div class="on-panel">
        <div class="kicker">Goes with</div>
        <h2 class="h3" style="margin:16px 0 14px; font-size:28px;">{cross_title}</h2>
        <p style="font-size:15.5px; line-height:1.7; color:var(--soft); max-width:42ch; margin-bottom:26px;">{cross_desc}</p>
        <a class="btn btn-ghost" href="{cross_url}">{cross_cta}</a>
      </div>
      <div class="on-green">
        <div class="kicker">Reviews</div>
        <h2 class="h3" style="margin:16px 0 14px; font-size:28px;">Collected at launch</h2>
        <p style="font-size:15.5px; line-height:1.7; max-width:42ch;">Review collection starts with the first orders from this site. No invented reviews, ever: this space stays empty until real customers fill it.</p>
      </div>
    </div>
  </section>
</main>

<!--FOOT-->
</body>
</html>
"""

for p in PRODUCTS:
    cross = CROSS[p["slug"]]
    html = TEMPLATE.format(
        award_block=AWARD_BLOCK if p["award"] else "",
        cross_title=cross[0], cross_desc=cross[1], cross_url=cross[2], cross_cta=cross[3],
        **{k: v for k, v in p.items() if k != "award"},
    )
    out = ROOT / "pages" / f"product-{p['slug']}.html"
    out.write_text(html)
    print("wrote", out.name)
