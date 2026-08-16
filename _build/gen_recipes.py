#!/usr/bin/env python3
"""Generate the recipes hub and the three launch posts, with schema.org/Recipe markup."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent

RECIPES = [
    {
        "slug": "chimichurri-eggs-on-toast",
        "title": "Chimichurri eggs on toast",
        "kicker": "Ten minutes",
        "intro": "The fastest argument for keeping a jar in the fridge. This is how chimichurri gets used on a Tuesday, not just at the weekend asado.",
        "time_prep": "PT5M", "time_cook": "PT5M", "time_total": "PT10M",
        "time_human": "10 minutes, start to plate",
        "serves": "1 (scales as far as your pan does)",
        "uses": ("chimi-churri", "Chimi Churri"),
        "ingredients": [
            "2 eggs",
            "1 thick slice of good bread",
            "1 heaped teaspoon Bacanas Chimi Churri, plus more to finish",
            "Butter, for the pan",
        ],
        "steps": [
            "Toast the bread. Butter it properly: the chimichurri needs something to sink into.",
            "Fry the eggs in butter over a medium heat until the whites are set and the edges have some colour.",
            "Slide the eggs onto the toast. Spoon the chimichurri over the hot eggs so the oil loosens and the herbs wake up.",
            "Finish with a little more straight from the jar. No salt needed: the Patagonian salt in the jar has done it.",
        ],
        "tip": "Swap in Chilli Churri if your morning needs a louder start.",
    },
    {
        "slug": "asado-steak-the-argentine-way",
        "title": "Asado steak, the Argentine way",
        "kicker": "The main event",
        "intro": "In Argentina the sauce never goes on the fire, it goes on the steak while it rests. Salt, fire, patience, chimichurri. That's the whole recipe.",
        "time_prep": "PT5M", "time_cook": "PT12M", "time_total": "PT25M",
        "time_human": "25 minutes, including the rest (do not skip the rest)",
        "serves": "2",
        "uses": ("chimi-churri", "Chimi Churri"),
        "ingredients": [
            "2 ribeye or sirloin steaks, about 3cm thick, at room temperature",
            "Coarse salt",
            "2 tablespoons Bacanas Chimi Churri (or Chilli Churri)",
        ],
        "steps": [
            "Take the steaks out of the fridge 45 minutes before cooking. Salt them generously on both sides: salt is the only seasoning that touches raw meat in an asado.",
            "Get a grill, barbecue or heavy pan properly hot. No oil on the steak if the pan is seasoned, a whisper if not.",
            "Cook without moving them: about 3 to 4 minutes a side for medium-rare on a 3cm steak, turning once. Trust the crust.",
            "Rest the steaks on a warm plate for a full 8 to 10 minutes. Spoon the chimichurri over the top as they rest, so it mixes with the juices.",
            "Slice against the grain and pour the plate juices, now half chimichurri and half steak, back over.",
        ],
        "tip": "Never cook the chimichurri. Heat kills the herbs, and the resting meat warms it exactly enough.",
    },
    {
        "slug": "roast-potatoes-with-chimichurri",
        "title": "Roast potatoes with chimichurri",
        "kicker": "Sunday's supporting act",
        "intro": "Crisp roast potatoes tossed in chimichurri the moment they leave the oven. Once you've done this you will not go back to plain.",
        "time_prep": "PT10M", "time_cook": "PT40M", "time_total": "PT50M",
        "time_human": "50 minutes, mostly oven",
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
            "Heat the oil in a roasting tray in the oven until shimmering. Add the potatoes, turn to coat, and roast for 35 to 40 minutes, turning once, until deep gold.",
            "Tip the hot potatoes into a bowl, add the chimichurri, and toss immediately: the residual heat carries the garlic and herbs into every crevice.",
            "Taste before you salt. The jar has probably done it for you.",
        ],
        "tip": "The same move works on roast chicken, cauliflower and halloumi.",
    },
]

POST = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Bacanas Recipes</title>
<meta name="description" content="{intro}">
<link rel="icon" type="image/png" href="assets/mark-ink.png">
<link rel="stylesheet" href="css/site.css">
<script type="application/ld+json">
{schema}
</script>
</head>
<body>
<!--NAV-->

<article class="wrap">
  <header class="page-head">
    <div class="kicker"><a class="u" href="recipes.html" style="color:var(--terra);">Recipes</a> · {kicker}</div>
    <h1 class="display" style="max-width:20ch;">{title}</h1>
    <p class="lede">{intro}</p>
  </header>

  <div class="recipe">
    <aside class="recipe-side">
      <div class="kicker kicker-green">Ingredients</div>
      <p style="font-size:13.5px; color:var(--soft); margin:8px 0 16px;">Serves {serves}</p>
      <ul class="ing-list">
{ingredients_html}
      </ul>
      <div style="margin-top:26px; padding-top:22px; border-top:1px solid var(--line);">
        <div class="kicker kicker-green">Time</div>
        <p style="font-size:14.5px; color:var(--soft); margin-top:8px;">{time_human}</p>
      </div>
      <button type="button" class="btn btn-terra btn-block" style="margin-top:24px;" onclick="addToBasket('{uses_slug}')">Add {uses_title} to basket</button>
    </aside>

    <div>
      <div class="kicker kicker-green">Method</div>
      <ol class="step-list" style="margin-top:16px;">
{steps_html}
      </ol>
      <div class="note note-green" style="margin-top:32px;">
        <b style="color:var(--ink);">The Argentine aside.</b> {tip}
      </div>
      <div class="ph" style="height:110px; margin-top:32px;">Photography to shoot: plate, hands, jar in frame</div>
      <p style="margin-top:28px;"><a class="link-terra" href="recipes.html">All recipes →</a></p>
    </div>
  </div>
</article>

<!--FOOT-->
</body>
</html>
"""

CARD = """    <article class="card">
      <a href="{slug}.html"><div class="ph" style="height:180px; border:0; border-bottom:1px solid var(--line); background:var(--panel);">Photography to shoot</div></a>
      <div class="card-body">
        <div class="meta">{kicker}</div>
        <h3><a href="{slug}.html">{title}</a></h3>
        <p>{intro}</p>
        <div class="card-foot"><a class="link-terra" href="{slug}.html">Read the recipe →</a></div>
      </div>
    </article>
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
        "recipeInstructions": [{"@type": "HowToStep", "text": s} for s in r["steps"]],
    }, indent=2)
    ing = "\n".join(f"        <li>{i}</li>" for i in r["ingredients"])
    steps = "\n".join(f"        <li><span>{s}</span></li>" for s in r["steps"])
    (ROOT / "pages" / f"{r['slug']}.html").write_text(POST.format(
        schema=schema, ingredients_html=ing, steps_html=steps,
        uses_slug=r["uses"][0], uses_title=r["uses"][1],
        **{k: v for k, v in r.items() if k not in ("ingredients", "steps", "uses")},
    ))
    print("wrote", r["slug"] + ".html")

cards = "".join(CARD.format(slug=r["slug"], kicker=r["kicker"], title=r["title"], intro=r["intro"]) for r in RECIPES)
ph_cards = "\n".join(
    f'    <div class="card" style="opacity:0.7;">'
    f'<div class="card-body"><div class="meta" style="color:var(--softer);">Placeholder · to write</div>'
    f'<h3 style="color:var(--softer);">{t}</h3></div></div>'
    for t in PLACEHOLDERS
)

HUB = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Recipes · Bacanas</title>
<meta name="description" content="What to do with a jar of Argentine chimichurri: eggs on toast, asado steak the Argentine way, roast potatoes and more.">
<link rel="icon" type="image/png" href="assets/mark-ink.png">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<!--NAV-->

<header class="wrap page-head">
  <div class="kicker">Recipes</div>
  <h1 class="display">Not just for steak.</h1>
  <p class="lede">How an Argentinian actually eats chimichurri: on eggs, on potatoes, on toast, and yes, on everything that comes off the fire.</p>
</header>

<section class="wrap" style="padding-bottom:60px;">
  <div class="cards cards-3">
{cards}
  </div>
</section>

<section class="wrap" style="padding-bottom:84px;">
  <div class="section-head">
    <div>
      <div class="kicker kicker-green">Coming next</div>
      <h2 class="h3" style="margin-top:10px;">Written and photographed after launch</h2>
    </div>
  </div>
  <div class="cards cards-3">
{ph_cards}
  </div>
</section>

<!--FOOT-->
</body>
</html>
"""
(ROOT / "pages" / "recipes.html").write_text(HUB)
print("wrote recipes.html")
