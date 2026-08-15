#!/usr/bin/env python3
"""Generate the four product pages from one template."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent

PRODUCTS = [
    {
        "slug": "chimi-churri",
        "title": "Chimi Churri",
        "label_line": "Premium Argentine Sauce",
        "price": "£6.95",
        "img": "assets/jar-chimichurri.jpg",
        "alt": "Chimi Churri jar on slate with parsley, garlic and Patagonian salt",
        "spec": "190ml · medium · Great Taste 2021",
        "desc": "The original family recipe, exactly as it is made for Betsabe's own table. Parsley, oregano, garlic, chilli and Patagonian sea salt, cut by hand and jarred in small batches in Hertfordshire. This is the jar that won a Great Taste star in 2021 — blind-tasted by chefs, buyers and food writers.",
        "ingredients": "Parsley, oregano, garlic (Isle of Wight), chilli and Patagonian sea salt are named on the label. ",
        "award": True,
    },
    {
        "slug": "chilli-churri",
        "title": "Chilli Churri",
        "label_line": "Premium Argentine Hot Sauce",
        "price": "£6.95",
        "img": "assets/jar-chillichurri.jpg",
        "alt": "Chilli Churri jar on slate",
        "spec": "190ml · hot · Argentine hot sauce",
        "desc": "The same family recipe with the heat turned up. Everything that makes the original what it is — the hand-cut garlic, the Patagonian salt, the herbs in front — with more chilli behind it. For steak, eggs and anything that has been anywhere near a grill.",
        "ingredients": "Parsley, oregano, garlic (Isle of Wight), chilli and Patagonian sea salt are named on the label. ",
        "award": False,
    },
    {
        "slug": "aubergines-escabeche",
        "title": "Aubergines Escabeche",
        "label_line": "Argentine Delicatessen",
        "price": "£5.50",
        "img": "assets/jar-aubergines.png",
        "alt": "Aubergines Escabeche jar",
        "spec": "Delicatessen · ready to serve",
        "desc": "Slow-marinated aubergines, ready to serve straight from the jar. In Argentina this is a picada staple — put it out with cheese, cured meat and bread and let people help themselves.",
        "ingredients": "Aubergines, marinated the traditional way. ",
        "award": False,
    },
    {
        "slug": "gift-box",
        "title": "Chimi + Chilli Gift Box",
        "label_line": "Two jars, boxed",
        "price": "£19.95",
        "img": "assets/jar-pair.jpg",
        "alt": "Chimi Churri and Chilli Churri jars together on slate",
        "spec": "Two jars · 190ml · gift boxed",
        "desc": "Both sauces — the Great Taste original and the hot one — boxed together. The present for the person who cooks over fire, or the household that argues about heat.",
        "ingredients": "Contains one jar each of Chimi Churri and Chilli Churri. Ingredients as per each jar. ",
        "award": False,
    },
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Bacanas</title>
<meta name="description" content="{label_line}. {spec}. Made in small batches in Hertfordshire from Betsabe's family recipe.">
<link rel="icon" type="image/png" href="assets/mark-ink.png">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<!--NAV-->

<main class="ground-cream on-cream" style="border-bottom:2px solid var(--ink);">
  <div class="cols-2" style="grid-template-columns: 5fr 7fr; align-items:stretch;">
    <div style="border-right:2px solid var(--ink); overflow:hidden;">
      <img src="{img}" alt="{alt}" style="width:100%; height:100%; min-height:520px; object-fit:cover;">
    </div>
    <div style="padding:72px 48px 64px;">
      <div class="micro" style="letter-spacing:0.24em; color:var(--n600); margin-bottom:18px;">{label_line}</div>
      <h1 style="font-size:clamp(38px, 4.5vw, 56px); line-height:1.02; letter-spacing:-0.035em; margin-bottom:14px;">{title}</h1>
      <div class="spec" style="color:var(--n600); margin-bottom:26px;">{spec}</div>
      <div style="font-weight:800; font-size:34px; margin-bottom:26px;">{price}</div>
      <p class="lead" style="color:var(--n700); max-width:52ch; margin-bottom:34px;">{desc}</p>
      <div style="display:flex; gap:12px; flex-wrap:wrap;">
        <button type="button" class="btn btn-ink" style="padding:16px 26px;" onclick="addToBasket('{slug}')">Add to basket — {price}</button>
        <a class="btn" style="border:2px solid var(--n400); color:var(--ink);" href="shop.html">All products</a>
      </div>
      {award_block}
    </div>
  </div>

  <div class="cols-3" style="border-top:2px solid var(--ink);">
    <div style="padding:40px 32px 48px; border-right:2px solid var(--n300);">
      <div class="micro" style="letter-spacing:0.2em; color:var(--n600); margin-bottom:14px;">Ingredients</div>
      <p style="font-size:14px; line-height:1.75; color:var(--n700);">{ingredients}</p>
      <div class="ph-frame ph-frame-cream" style="height:76px; margin-top:16px;">Full label declaration — to add from the pack</div>
    </div>
    <div style="padding:40px 32px 48px; border-right:2px solid var(--n300);">
      <div class="micro" style="letter-spacing:0.2em; color:var(--n600); margin-bottom:14px;">Allergens &amp; nutrition</div>
      <p style="font-size:14px; line-height:1.75; color:var(--n700);">Stated exactly as printed on the label, nothing more and nothing less.</p>
      <div class="ph-frame ph-frame-cream" style="height:76px; margin-top:16px;">Allergen &amp; nutrition panel — to add from the pack</div>
    </div>
    <div style="padding:40px 32px 48px;">
      <div class="micro" style="letter-spacing:0.2em; color:var(--n600); margin-bottom:14px;">How to use it</div>
      <p style="font-size:14px; line-height:1.75; color:var(--n700);">Over anything from the asado. Spooned onto steak as it rests. Stirred through eggs. Tossed with roast vegetables and potatoes. See the <a href="recipes.html">recipes</a>.</p>
    </div>
  </div>
</main>

<!-- Cross-sell -->
<section class="cols-2" style="align-items:center; border-bottom:2px solid var(--n800);">
  <div style="padding:56px 40px;">
    <div class="micro" style="letter-spacing:0.24em; color:var(--n500); margin-bottom:16px;">Goes with</div>
    <h2 style="font-size:28px; letter-spacing:-0.03em; margin-bottom:12px;">{cross_title}</h2>
    <p style="font-size:14px; line-height:1.75; color:var(--n400); max-width:46ch;">{cross_desc}</p>
  </div>
  <div style="padding:56px 40px;">
    <a href="{cross_url}" class="btn btn-outline">{cross_cta}</a>
  </div>
</section>

<!-- Reviews — placeholder until real reviews are collected -->
<section style="padding:48px 40px; border-bottom:2px solid var(--n800);">
  <div class="micro" style="letter-spacing:0.2em; color:var(--n600); margin-bottom:16px;">Reviews · placeholder — collect at launch</div>
  <p style="font-size:15px; line-height:1.7; color:var(--n400); max-width:56ch;">Review collection starts with the first orders from this site. No invented reviews, ever — this space stays empty until real customers fill it.</p>
</section>

<!--FOOT-->
</body>
</html>
"""

AWARD_BLOCK = """<div style="display:flex; align-items:center; gap:16px; margin-top:36px; border-top:2px solid var(--n300); padding-top:26px;">
        <img src="assets/great-taste.jpeg" alt="Great Taste 2021 one star" style="height:72px; width:auto;">
        <span style="font-size:13px; line-height:1.6; color:var(--n700); max-width:34ch;">Great Taste 2021 — judged blind by the Guild of Fine Food.</span>
      </div>"""

CROSS = {
    "chimi-churri": ("The gift box", "Both sauces, boxed. The present for the person who cooks over fire.", "product-gift-box.html", "See the gift box — £19.95"),
    "chilli-churri": ("The gift box", "Both sauces, boxed. One for the table, one for the brave.", "product-gift-box.html", "See the gift box — £19.95"),
    "aubergines-escabeche": ("Chimi Churri", "The Great Taste original. The escabeche's natural partner on a picada board.", "product-chimi-churri.html", "See Chimi Churri — £6.95"),
    "gift-box": ("Aubergines Escabeche", "Add the picada staple and the hamper builds itself.", "product-aubergines-escabeche.html", "See the escabeche — £5.50"),
}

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
