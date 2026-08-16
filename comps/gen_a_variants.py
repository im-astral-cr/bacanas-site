#!/usr/bin/env python3
"""Comp A layout, reworked on a white ground, with three type systems to choose from."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent

VARIANTS = [
    {
        "file": "a1-clean.html",
        "label": "A1 · Clean",
        "note": "One modern sans throughout. No serif. Crisp and contemporary.",
        "import": "https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400..800;1,9..40,400..700&display=swap",
        "display": '"DM Sans", system-ui, sans-serif',
        "body": '"DM Sans", system-ui, sans-serif',
        "display_weight": "700",
        "display_tracking": "-0.03em",
        "h1_size": "clamp(46px, 5vw, 72px)",
        "h1_style": "normal",
        "accent_style": "normal",
        "accent_weight": "700",
        "others": [("a2-classic.html", "See A2"), ("a3-editorial.html", "See A3")],
    },
    {
        "file": "a2-classic.html",
        "label": "A2 · Classic",
        "note": "Elegant high-contrast serif headlines over a neutral sans. Premium deli.",
        "import": "https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Inter:wght@400;500;600;700&display=swap",
        "display": '"Playfair Display", Georgia, serif',
        "body": '"Inter", system-ui, sans-serif',
        "display_weight": "600",
        "display_tracking": "-0.015em",
        "h1_size": "clamp(46px, 5.2vw, 76px)",
        "h1_style": "normal",
        "accent_style": "italic",
        "accent_weight": "600",
        "others": [("a1-clean.html", "See A1"), ("a3-editorial.html", "See A3")],
    },
    {
        "file": "a3-editorial.html",
        "label": "A3 · Editorial",
        "note": "Tall modern serif headlines, workhorse sans body. Chic and current.",
        "import": "https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Work+Sans:wght@400;500;600;700&display=swap",
        "display": '"Instrument Serif", Georgia, serif',
        "body": '"Work Sans", system-ui, sans-serif',
        "display_weight": "400",
        "display_tracking": "-0.02em",
        "h1_size": "clamp(52px, 6vw, 88px)",
        "h1_style": "normal",
        "accent_style": "italic",
        "accent_weight": "400",
        "others": [("a1-clean.html", "See A1"), ("a2-classic.html", "See A2")],
    },
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{label} · Bacanas</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/png" href="../assets/mark-ink.png">
<style>
@import url('{import_url}');

:root {{
  --white: #ffffff;
  --panel: #f6f6f4;
  --panel-2: #eeeeeb;
  --line: #e4e4e0;
  --ink: #1f1f1d;
  --soft: #63635e;
  --green: #3f5230;
  --green-deep: #2b3a1f;
  --terra: #c05a2f;
  --terra-deep: #a4491f;
  --display: {display};
  --body: {body};
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--white); color: var(--ink); font-family: var(--body); font-size: 16px; line-height: 1.6; -webkit-font-smoothing: antialiased; }}
img {{ display: block; max-width: 100%; }}
a {{ color: inherit; }}
h1, h2, h3 {{ font-family: var(--display); font-weight: {display_weight}; letter-spacing: {display_tracking}; margin: 0; line-height: 1.1; }}
.wrap {{ max-width: 1200px; margin: 0 auto; padding: 0 32px; }}
.btn {{
  display: inline-flex; align-items: center; gap: 8px; text-decoration: none; cursor: pointer;
  font-family: var(--body); font-weight: 600; font-size: 15px;
  padding: 14px 26px; border-radius: 8px; border: 0;
}}
.btn-terra {{ background: var(--terra); color: #fff; }}
.btn-terra:hover {{ background: var(--terra-deep); }}
.btn-ghost {{ background: transparent; color: var(--ink); border: 1.5px solid var(--line); padding: 12.5px 24px; }}
.btn-ghost:hover {{ border-color: var(--ink); }}
.kicker {{ font-family: var(--body); font-size: 12px; font-weight: 600; letter-spacing: 0.18em; text-transform: uppercase; color: var(--terra); }}

.topbar {{ background: var(--green-deep); color: #e8e6dc; font-family: var(--body); font-size: 13px; letter-spacing: 0.05em; text-align: center; padding: 10px 16px; }}
.nav {{ display: flex; align-items: center; justify-content: space-between; padding: 22px 0; border-bottom: 1px solid var(--line); }}
.nav-links {{ display: flex; gap: 32px; font-size: 15px; font-weight: 500; }}
.nav-links a {{ text-decoration: none; }}
.nav-links a:hover {{ color: var(--terra); }}
.brand {{ display: flex; align-items: center; gap: 14px; text-decoration: none; }}

.hero {{ display: grid; grid-template-columns: 1.02fr 0.98fr; gap: 60px; align-items: center; padding: 60px 0 76px; }}
.hero h1 {{ font-size: {h1_size}; line-height: 1.03; font-style: {h1_style}; }}
.hero h1 .accent {{ color: var(--green); font-style: {accent_style}; font-weight: {accent_weight}; }}
.hero .lede {{ font-size: 18px; color: var(--soft); max-width: 46ch; margin: 26px 0 34px; }}
.est {{ display: flex; align-items: center; gap: 10px; font-family: var(--body); font-size: 12px; font-weight: 600; letter-spacing: 0.16em; text-transform: uppercase; color: var(--soft); margin-bottom: 20px; }}
.est::before {{ content: ""; width: 32px; height: 2px; background: var(--terra); }}
.hero-photo {{ position: relative; }}
.hero-photo img.jar {{ border-radius: 6px; width: 100%; height: 560px; object-fit: cover; object-position: 60% 50%; }}
.badge {{ position: absolute; left: -24px; bottom: 36px; width: 108px; height: 108px; border-radius: 50%; background: #fff; padding: 10px; box-shadow: 0 8px 28px rgba(31,31,29,0.16); }}
.badge img {{ width: 100%; height: 100%; object-fit: contain; }}

.trust {{ background: var(--panel); border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }}
.trust-row {{ display: flex; justify-content: space-between; gap: 24px; padding: 18px 0; flex-wrap: wrap; font-size: 14.5px; color: var(--soft); }}
.trust-row b {{ color: var(--ink); font-weight: 600; }}

.section {{ padding: 84px 0; }}
.section-head {{ display: flex; align-items: end; justify-content: space-between; gap: 24px; margin-bottom: 38px; }}
.section-head h2 {{ font-size: 42px; margin-top: 12px; }}
.cards {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px; }}
.card {{ background: var(--white); border: 1px solid var(--line); border-radius: 8px; overflow: hidden; display: flex; flex-direction: column; transition: box-shadow 160ms ease, transform 160ms ease; }}
.card:hover {{ box-shadow: 0 14px 34px rgba(31,31,29,0.10); transform: translateY(-2px); }}
.card img {{ height: 236px; width: 100%; object-fit: cover; }}
.card-body {{ padding: 22px; display: flex; flex-direction: column; gap: 9px; flex: 1; }}
.card h3 {{ font-size: 24px; }}
.card .meta {{ font-family: var(--body); font-size: 11.5px; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: var(--green); }}
.card p {{ margin: 0; font-size: 14.5px; color: var(--soft); flex: 1; }}
.card-foot {{ display: flex; align-items: center; justify-content: space-between; margin-top: 14px; }}
.price {{ font-family: var(--display); font-size: 25px; font-weight: {display_weight}; }}
.add {{ background: var(--ink); color: #fff; border: 0; border-radius: 8px; padding: 11px 18px; font-family: var(--body); font-weight: 600; font-size: 14px; cursor: pointer; }}
.add:hover {{ background: var(--terra); }}

.founder {{ background: var(--green-deep); color: #eceadf; border-radius: 10px; overflow: hidden; display: grid; grid-template-columns: 1.15fr 0.85fr; }}
.founder-txt {{ padding: 76px 64px; }}
.founder-txt .kicker {{ color: #cbbd8e; }}
.founder-txt blockquote {{ font-family: var(--display); font-style: italic; font-weight: {display_weight}; font-size: clamp(26px, 2.6vw, 34px); line-height: 1.34; margin: 22px 0 28px; }}
.founder-txt p {{ color: #bab6a5; max-width: 52ch; margin: 0; }}
.sig {{ display: flex; align-items: center; gap: 14px; margin-top: 32px; }}
.sig img {{ width: 46px; height: 46px; filter: invert(0.92); }}
.sig b {{ font-family: var(--display); font-size: 19px; font-weight: {display_weight}; display: block; }}
.sig span {{ font-family: var(--body); font-size: 13px; color: #bab6a5; }}
.founder-photo {{ position: relative; background: #35452a; min-height: 480px; }}
.ph-note {{ position: absolute; inset: 24px; border: 1.5px dashed rgba(236,234,223,0.35); border-radius: 6px; display: flex; align-items: flex-end; padding: 20px; font-family: var(--body); font-size: 12px; letter-spacing: 0.12em; text-transform: uppercase; color: rgba(236,234,223,0.75); }}

.sourcing {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }}
.s-card {{ background: var(--panel); border-radius: 8px; padding: 32px; }}
.s-card img {{ height: 92px; width: auto; margin-bottom: 20px; }}
.s-card .ph {{ height: 92px; border: 1.5px dashed #c9c9c3; border-radius: 6px; display: flex; align-items: center; justify-content: center; font-family: var(--body); font-size: 11.5px; letter-spacing: 0.1em; text-transform: uppercase; color: #8d8d86; margin-bottom: 20px; }}
.s-card .where {{ font-family: var(--body); font-size: 11.5px; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase; color: var(--terra); margin-bottom: 10px; }}
.s-card h3 {{ font-size: 23px; margin-bottom: 9px; }}
.s-card p {{ margin: 0; font-size: 14.5px; color: var(--soft); }}

.newsletter {{ background: var(--panel); border-radius: 10px; padding: 56px 64px; display: grid; grid-template-columns: 1fr auto; gap: 40px; align-items: center; }}
.newsletter h2 {{ font-size: 34px; }}
.newsletter p {{ color: var(--soft); margin: 10px 0 0; }}
.nl-form {{ display: flex; gap: 10px; }}
.nl-form input {{ border: 1.5px solid var(--line); background: #fff; border-radius: 8px; padding: 14px 20px; font-family: var(--body); font-size: 15px; min-width: 280px; }}

footer {{ padding: 48px 0 56px; color: var(--soft); font-size: 14px; }}
.foot-row {{ display: flex; justify-content: space-between; align-items: center; gap: 24px; border-top: 1px solid var(--line); padding-top: 32px; flex-wrap: wrap; }}

.comp-tag {{ position: fixed; right: 18px; bottom: 18px; z-index: 99; background: var(--ink); color: #fff; border-radius: 8px; padding: 10px 18px; font-family: var(--body); font-size: 13px; font-weight: 600; display: flex; gap: 14px; align-items: center; }}
.comp-tag a {{ color: #b9b9b2; text-decoration: none; }}
.comp-tag a:hover {{ color: #fff; }}

@media (max-width: 900px) {{
  .hero, .founder {{ grid-template-columns: 1fr; }}
  .cards, .sourcing {{ grid-template-columns: 1fr 1fr; }}
  .newsletter {{ grid-template-columns: 1fr; padding: 40px 32px; }}
  .hero-photo img.jar {{ height: 380px; }}
  .founder-txt {{ padding: 48px 32px; }}
}}
@media (max-width: 600px) {{ .cards, .sourcing {{ grid-template-columns: 1fr; }} .nav-links {{ display: none; }} }}
</style>
</head>
<body>

<div class="topbar">Great Taste 2021 ★ &nbsp;·&nbsp; Free UK delivery over £30 &nbsp;·&nbsp; Made in small batches in Hertfordshire</div>

<div class="wrap">
  <nav class="nav">
    <a class="brand" href="#">
      <img src="../assets/mark-ink.png" alt="" style="height:40px; width:40px;">
      <img src="../assets/wordmark-ink.png" alt="Bacanas" style="height:15px; width:auto;">
    </a>
    <div class="nav-links">
      <a href="#">Shop</a><a href="#">Our Story</a><a href="#">Recipes</a><a href="#">Wholesale</a><a href="#">Contact</a>
    </div>
    <a class="btn btn-terra" style="padding:11px 20px; font-size:14px;" href="#">Basket (0)</a>
  </nav>
</div>

<header class="wrap">
  <div class="hero">
    <div>
      <div class="est">Est. Rosario, Argentina</div>
      <h1>Chimichurri, <span class="accent">as it's meant</span> to taste.</h1>
      <p class="lede">A family recipe from Betsabe's Sunday asados, made here in small batches with Patagonian sea salt, Isle of Wight garlic and nothing artificial.</p>
      <div style="display:flex; gap:14px; flex-wrap:wrap;">
        <a class="btn btn-terra" href="#">Shop the sauces</a>
        <a class="btn btn-ghost" href="#">Meet Betsabe</a>
      </div>
    </div>
    <div class="hero-photo">
      <img class="jar" src="../assets/jar-chillichurri.jpg" alt="Chilli Churri jar on slate with chillies, garlic and parsley">
      <div class="badge"><img src="../assets/great-taste.jpeg" alt="Great Taste 2021"></div>
    </div>
  </div>
</header>

<div class="trust">
  <div class="wrap trust-row">
    <span><b>Great Taste 2021</b> — judged, not claimed</span>
    <span><b>Six ingredients</b> — two named on the label</span>
    <span><b>Small batches</b> — made by the founder</span>
    <span><b>Genuinely Argentine</b> — not "South American-style"</span>
  </div>
</div>

<section class="wrap section">
  <div class="section-head">
    <div>
      <div class="kicker">The sauces</div>
      <h2>Five sauces. One promise.</h2>
    </div>
    <a href="#" style="font-weight:600; color:var(--green); text-decoration:none;">All products →</a>
  </div>
  <div class="cards">
    <div class="card">
      <img src="../assets/jar-chimichurri.jpg" alt="Chimi Churri">
      <div class="card-body">
        <div class="meta">190ml · Medium · ★ 2021</div>
        <h3>Chimi Churri</h3>
        <p>The original family recipe. Parsley, oregano, garlic, chilli, Patagonian salt.</p>
        <div class="card-foot"><span class="price">£6.95</span><button class="add">Add to basket</button></div>
      </div>
    </div>
    <div class="card">
      <img src="../assets/jar-chillichurri.jpg" alt="Chilli Churri">
      <div class="card-body">
        <div class="meta">190ml · Hot</div>
        <h3>Chilli Churri</h3>
        <p>The same recipe with the heat turned up. For steak, eggs and the grill.</p>
        <div class="card-foot"><span class="price">£6.95</span><button class="add">Add to basket</button></div>
      </div>
    </div>
    <div class="card">
      <img src="../assets/jar-aubergines.png" alt="Aubergines Escabeche">
      <div class="card-body">
        <div class="meta">Delicatessen</div>
        <h3>Aubergines Escabeche</h3>
        <p>Slow-marinated, ready to serve. A picada staple.</p>
        <div class="card-foot"><span class="price">£5.50</span><button class="add">Add to basket</button></div>
      </div>
    </div>
    <div class="card">
      <img src="../assets/jar-pair.jpg" alt="Gift box">
      <div class="card-body">
        <div class="meta">Two jars · Gift boxed</div>
        <h3>Chimi + Chilli Gift Box</h3>
        <p>Both sauces, boxed. For the person who cooks over fire.</p>
        <div class="card-foot"><span class="price">£19.95</span><button class="add">Add to basket</button></div>
      </div>
    </div>
  </div>
</section>

<section class="wrap" style="padding-bottom:84px;">
  <div class="founder">
    <div class="founder-txt">
      <div class="kicker">The founder</div>
      <blockquote>"Growing up in Rosario, food was never just food. Chimichurri was always on the table. When I moved to the UK I couldn't find one that tasted like home — so I made it."</blockquote>
      <p>Bacanas is a small family business run by Betsabe, an Argentinian mum in Hertfordshire. Every jar follows her family's traditional recipe, made in small batches. Not South American-inspired. Argentine.</p>
      <div class="sig">
        <img src="../assets/mark-ink.png" alt="">
        <div><b>Betsabe &amp; Valentina</b><span>Founders · Familia Bacanas</span></div>
      </div>
    </div>
    <div class="founder-photo"><div class="ph-note">Portrait of Betsabe — to shoot</div></div>
  </div>
</section>

<section class="wrap" style="padding-bottom:84px;">
  <div class="section-head">
    <div>
      <div class="kicker">Sourcing</div>
      <h2>Zero compromise, from the ground up.</h2>
    </div>
  </div>
  <div class="sourcing">
    <div class="s-card">
      <img src="../assets/patagonian-salt.jpg" alt="Patagonian sea salt">
      <div class="where">Patagonia, Argentina</div>
      <h3>Sea salt</h3>
      <p>Harvested at the edge of the Atlantic. It seasons without sharpness, so the herbs stay in front.</p>
    </div>
    <div class="s-card">
      <div class="ph">Photograph to shoot</div>
      <div class="where">Isle of Wight, England</div>
      <h3>Garlic</h3>
      <p>British-grown, cured properly, cut by hand. The garlic is what separates a chimichurri from a marinade.</p>
    </div>
    <div class="s-card">
      <img src="../assets/great-taste.jpeg" alt="Great Taste 2021">
      <div class="where">Guild of Fine Food</div>
      <h3>Judged, not claimed</h3>
      <p>A Great Taste star in 2021 for the original recipe, blind-tasted by chefs, buyers and food writers.</p>
    </div>
  </div>
</section>

<section class="wrap" style="padding-bottom:84px;">
  <div class="newsletter">
    <div>
      <h2>Ten per cent off your first jar</h2>
      <p>Recipes, market dates and the odd Argentine opinion about how to cook steak.</p>
    </div>
    <form class="nl-form" onsubmit="return false;">
      <input type="email" placeholder="Email address">
      <button class="btn btn-terra" type="submit">Sign up</button>
    </form>
  </div>
</section>

<footer class="wrap">
  <div class="foot-row">
    <img src="../assets/wordmark-ink.png" alt="Bacanas" style="height:16px; opacity:0.8;">
    <span>Born in Argentina · Made in the UK · Hertfordshire, England</span>
    <span>Instagram · Facebook · WhatsApp</span>
  </div>
</footer>

<div class="comp-tag">{label} — {note} <a href="{other1_url}">{other1_label}</a> <a href="{other2_url}">{other2_label}</a></div>

</body>
</html>
"""

for v in VARIANTS:
    html = TEMPLATE.format(
        label=v["label"], note=v["note"], import_url=v["import"],
        display=v["display"], body=v["body"],
        display_weight=v["display_weight"], display_tracking=v["display_tracking"],
        h1_size=v["h1_size"], h1_style=v["h1_style"],
        accent_style=v["accent_style"], accent_weight=v["accent_weight"],
        other1_url=v["others"][0][0], other1_label=v["others"][0][1],
        other2_url=v["others"][1][0], other2_label=v["others"][1][1],
    )
    (ROOT / v["file"]).write_text(html)
    print("wrote", v["file"])
