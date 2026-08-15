#!/usr/bin/env python3
"""Generate the recipes hub + three launch recipe posts, with schema.org/Recipe markup."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent

RECIPES = [
    {
        "slug": "chimichurri-eggs-on-toast",
        "title": "Chimichurri eggs on toast",
        "kicker": "Ten minutes · two ingredients you already have",
        "intro": "The fastest argument for keeping a jar in the fridge. This is how chimichurri gets used on a Tuesday, not just at the weekend asado.",
        "time_prep": "PT5M", "time_cook": "PT5M", "time_total": "PT10M",
        "time_human": "10 minutes",
        "serves": "1 (scales as far as your pan does)",
        "uses": ("chimi-churri", "Chimi Churri"),
        "ingredients": [
            "2 eggs",
            "1 thick slice of good bread",
            "1 heaped teaspoon Bacanas Chimi Churri, plus more to finish",
            "Butter, for the pan",
        ],
        "steps": [
            "Toast the bread. Butter it properly — the chimichurri needs something to sink into.",
            "Fry the eggs in butter over a medium heat until the whites are set and the edges have some colour.",
            "Slide the eggs onto the toast. Spoon the chimichurri over the hot eggs so the oil loosens and the herbs wake up.",
            "Finish with a little more straight from the jar. No salt needed — the Patagonian salt in the jar has done it.",
        ],
        "tip": "Swap in Chilli Churri if your morning needs a louder start.",
    },
    {
        "slug": "asado-steak-the-argentine-way",
        "title": "Asado steak, the Argentine way",
        "kicker": "The main event · 25 minutes plus a proper rest",
        "intro": "In Argentina the sauce never goes on the fire — it goes on the steak while it rests. Salt, fire, patience, chimichurri. That's the whole recipe.",
        "time_prep": "PT5M", "time_cook": "PT12M", "time_total": "PT25M",
        "time_human": "25 minutes (including the rest — do not skip the rest)",
        "serves": "2",
        "uses": ("chimi-churri", "Chimi Churri"),
        "ingredients": [
            "2 ribeye or sirloin steaks, about 3cm thick, at room temperature",
            "Coarse salt",
            "2 tablespoons Bacanas Chimi Churri (or Chilli Churri)",
        ],
        "steps": [
            "Take the steaks out of the fridge 45 minutes before cooking. Salt them generously on both sides — salt is the only seasoning that touches raw meat in an asado.",
            "Get a grill, barbecue or heavy pan properly hot. No oil on the steak if the pan is seasoned; a whisper if not.",
            "Cook without moving them: about 3–4 minutes a side for medium-rare on a 3cm steak, turning once. Trust the crust.",
            "Rest the steaks on a warm plate for a full 8–10 minutes. Spoon the chimichurri over the top as they rest, so it mixes with the juices.",
            "Slice against the grain and pour the plate juices — now half chimichurri, half steak — back over.",
        ],
        "tip": "Never cook the chimichurri. Heat kills the herbs; the resting meat warms it exactly enough.",
    },
    {
        "slug": "roast-potatoes-with-chimichurri",
        "title": "Roast potatoes with chimichurri",
        "kicker": "Sunday's supporting act · 50 minutes, mostly oven",
        "intro": "Crisp roast potatoes tossed in chimichurri the moment they leave the oven. Once you've done this you will not go back to plain.",
        "time_prep": "PT10M", "time_cook": "PT40M", "time_total": "PT50M",
        "time_human": "50 minutes",
        "serves": "4 as a side",
        "uses": ("chimi-churri", "Chimi Churri"),
        "ingredients": [
            "1kg floury potatoes (Maris Piper work), cut into large chunks",
            "3 tablespoons neutral oil",
            "Salt",
            "2 heaped tablespoons Bacanas Chimi Churri",
        ],
        "steps": [
            "Heat the oven to 200°C fan. Parboil the potatoes in salted water for 8 minutes, drain, and shake the pan hard to rough up the edges.",
            "Heat the oil in a roasting tray in the oven until shimmering. Add the potatoes, turn to coat, and roast for 35–40 minutes, turning once, until deep gold.",
            "Tip the hot potatoes into a bowl, add the chimichurri, and toss immediately — the residual heat carries the garlic and herbs into every crevice.",
            "Taste before you salt. The jar has probably done it for you.",
        ],
        "tip": "The same move works on roast chicken, cauliflower and halloumi.",
    },
]

POST_TEMPLATE = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Bacanas Recipes</title>
<meta name="description" content="{intro}">
<link rel="icon" type="image/png" href="assets/mark-ink.png">
<link rel="stylesheet" href="css/site.css">
<script type="application/ld+json">
{schema}
</script>
</head>
<body>
<!--NAV-->

<article>
  <header class="page-head" style="border-bottom:2px solid var(--cream);">
    <div class="eyebrow" style="margin-bottom:22px;"><a class="u" href="recipes.html" style="color:var(--n500);">Recipes</a> · {kicker}</div>
    <h1 class="display" style="font-size:clamp(36px, 4.6vw, 58px); max-width:22ch;">{title}</h1>
    <p class="lead" style="color:var(--n400); max-width:52ch; margin-top:20px;">{intro}</p>
  </header>

  <div class="ground-cream on-cream" style="border-bottom:2px solid var(--ink);">
    <div class="cols-2" style="grid-template-columns:5fr 7fr; align-items:start;">
      <div style="padding:56px 40px; border-right:2px solid var(--n300);">
        <div class="micro" style="letter-spacing:0.2em; color:var(--n600); margin-bottom:20px;">Ingredients · serves {serves}</div>
        <ul style="margin:0; padding:0; list-style:none;">
{ingredients_html}
        </ul>
        <div style="margin-top:32px; border-top:2px solid var(--n300); padding-top:22px;">
          <div class="micro" style="letter-spacing:0.2em; color:var(--n600); margin-bottom:10px;">Time</div>
          <p style="font-size:14px; color:var(--n700); margin:0;">{time_human}</p>
        </div>
        <div style="margin-top:26px;">
          <button type="button" class="btn btn-ink btn-row" onclick="addToBasket('{uses_slug}')">Add {uses_title} — to basket</button>
        </div>
      </div>
      <div style="padding:56px 48px;">
        <div class="micro" style="letter-spacing:0.2em; color:var(--n600); margin-bottom:20px;">Method</div>
        <ol style="margin:0; padding:0; list-style:none; counter-reset:step;">
{steps_html}
        </ol>
        <div style="margin-top:36px; border-top:2px solid var(--n300); padding-top:22px;">
          <div class="micro" style="letter-spacing:0.2em; color:var(--n600); margin-bottom:10px;">The Argentine aside</div>
          <p style="font-size:14px; line-height:1.75; color:var(--n700); max-width:52ch; margin:0;">{tip}</p>
        </div>
      </div>
    </div>
  </div>

  <div style="padding:48px 40px; border-bottom:2px solid var(--n800); display:flex; justify-content:space-between; align-items:center; gap:24px; flex-wrap:wrap;">
    <span class="micro" style="letter-spacing:0.2em; color:var(--n500);">Photography to shoot — plate, hands, jar in frame</span>
    <a class="u navlink" href="recipes.html">All recipes →</a>
  </div>
</article>

<!--FOOT-->
</body>
</html>
"""

HUB_CARD = """    <a href="{slug}.html" class="u" style="display:block; padding:36px 32px 44px; border-right:2px solid var(--n300); text-decoration:none;">
      <div class="micro" style="letter-spacing:0.2em; color:var(--n600); margin-bottom:14px;">{kicker}</div>
      <h3 style="font-size:25px; letter-spacing:-0.02em; margin-bottom:10px;">{title}</h3>
      <p style="font-size:14px; line-height:1.7; color:var(--n700); margin:0;">{intro}</p>
      <div class="navlink" style="margin-top:18px;">Read the recipe →</div>
    </a>
"""

PLACEHOLDERS = [
    "Chimichurri cheese toastie",
    "Halloumi with Chilli Churri",
    "Chimichurri roast chicken",
    "A picada board, properly",
    "Provoleta at home",
    "Chimichurri butter for corn",
]

for r in RECIPES:
    schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "Recipe",
        "name": r["title"],
        "author": {"@type": "Organization", "name": "Bacanas"},
        "description": r["intro"],
        "prepTime": r["time_prep"],
        "cookTime": r["time_cook"],
        "totalTime": r["time_total"],
        "recipeYield": r["serves"],
        "recipeCuisine": "Argentine",
        "recipeIngredient": r["ingredients"],
        "recipeInstructions": [
            {"@type": "HowToStep", "text": s} for s in r["steps"]
        ],
    }, indent=2)
    ing = "\n".join(
        f'          <li style="font-size:15px; line-height:1.6; padding:12px 0; border-bottom:2px solid var(--n300);">{i}</li>'
        for i in r["ingredients"]
    )
    steps = "\n".join(
        f'          <li style="display:grid; grid-template-columns:48px 1fr; gap:18px; padding:16px 0; border-bottom:2px solid var(--n300);">'
        f'<span style="font-weight:800; font-size:13px; color:var(--n500);">{i+1:02d}</span>'
        f'<span style="font-size:15px; line-height:1.7;">{s}</span></li>'
        for i, s in enumerate(r["steps"])
    )
    html = POST_TEMPLATE.format(
        schema=schema, ingredients_html=ing, steps_html=steps,
        uses_slug=r["uses"][0], uses_title=r["uses"][1],
        **{k: v for k, v in r.items() if k not in ("ingredients", "steps", "uses")},
    )
    (ROOT / "pages" / f"{r['slug']}.html").write_text(html)
    print("wrote", r["slug"] + ".html")

# hub page
cards = "".join(HUB_CARD.format(slug=r["slug"], kicker=r["kicker"].split("·")[1].strip().capitalize() if "·" in r["kicker"] else r["kicker"], title=r["title"], intro=r["intro"]) for r in RECIPES)
ph = "\n".join(
    f'    <div style="padding:36px 32px 44px; border-right:2px solid var(--n300);">'
    f'<div class="micro" style="letter-spacing:0.2em; color:var(--n600); margin-bottom:14px;">Placeholder · to write</div>'
    f'<h3 style="font-size:25px; letter-spacing:-0.02em; color:var(--n500); margin:0;">{t}</h3></div>'
    for t in PLACEHOLDERS
)

HUB = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Recipes — Bacanas</title>
<meta name="description" content="What to do with a jar of Argentine chimichurri: eggs on toast, asado steak the Argentine way, roast potatoes and more.">
<link rel="icon" type="image/png" href="assets/mark-ink.png">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<!--NAV-->

<header class="page-head" style="border-bottom:2px solid var(--cream);">
  <h1 class="kicker" style="margin-bottom:20px;">Recipes</h1>
  <p class="display">Not just for steak.</p>
  <p class="lead" style="color:var(--n400); max-width:52ch; margin-top:18px;">How an Argentinian actually eats chimichurri: on eggs, on potatoes, on toast, and — yes — on everything that comes off the fire.</p>
</header>

<section class="ground-cream on-cream" style="border-bottom:2px solid var(--ink);">
  <div class="cols-3" style="border-top:0;">
{cards}
  </div>
  <div class="cols-3" style="border-top:2px solid var(--n300);">
{ph}
  </div>
</section>

<!--FOOT-->
</body>
</html>
"""
(ROOT / "pages" / "recipes.html").write_text(HUB)
print("wrote recipes.html")
