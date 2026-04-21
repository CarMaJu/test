#!/usr/bin/env python3
"""
RecipeHub Newsletter Generator
Generates a styled HTML newsletter from catalog.json.
Usage: python3 generate_newsletter.py
Output: newsletter.html in the same directory as catalog.json
"""

import json
import sys
from datetime import date
from html import escape
from pathlib import Path

BASE = Path(__file__).parent
CATALOG_PATH = BASE / "mnt/Exercise-2-RecipeHub/recipes/catalog.json"
OUTPUT_PATH = BASE / "mnt/Exercise-2-RecipeHub/newsletter.html"

COOKING_TIPS = [
    ("Salt your pasta water generously", "It should taste like the sea. This is your only chance to season the pasta itself — not just the sauce."),
    ("Let meat rest before cutting", "Resting allows juices to redistribute. Cut too soon and they run out onto your board instead of staying in the meat."),
    ("Mise en place saves everything", "Chop, measure, and prep all ingredients before you heat the pan. Cooking moves fast — preparation keeps you calm."),
    ("Toast your spices", "Dry-toast whole or ground spices in a hot pan for 30–60 seconds before using. It unlocks oils and doubles the aroma."),
    ("Deglaze for a free sauce", "After searing meat or veg, pour a splash of wine, stock, or water into the hot pan and scrape up the brown bits. Instant flavour."),
    ("Use pasta water like liquid gold", "A ladle of starchy pasta water emulsifies sauces and helps them cling. Never drain without saving a cup."),
    ("Taste as you go", "Seasoning at the end is damage control. Tasting throughout the cook is how you build flavour layer by layer."),
]

MONTH_NAMES = [
    "", "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

SEASON_MAP = {
    "spring": ["March", "April", "May"],
    "summer": ["June", "July", "August"],
    "autumn": ["September", "October", "November"],
    "winter": ["December", "January", "February"],
}

def current_season():
    month = date.today().month
    for season, months in SEASON_MAP.items():
        if MONTH_NAMES[month] in months:
            return season
    return None

def difficulty_badge(level):
    colors = {"easy": "#27ae60", "medium": "#f39c12", "hard": "#e74c3c"}
    labels = {"easy": "Easy", "medium": "Medium", "hard": "Hard"}
    color = colors.get(level, "#888")
    label = labels.get(level, level.capitalize())
    return f'<span style="background:{color};color:#fff;padding:2px 10px;border-radius:12px;font-size:12px;font-weight:600;">{label}</span>'

def stars(rating):
    full = int(rating)
    return "★" * full + ("½" if rating - full >= 0.5 else "") + "☆" * (5 - full - (1 if rating - full >= 0.5 else 0))

def diet_emoji(diet):
    return {"vegan": "🌱", "vegetarian": "🥦", "omnivore": "🍗"}.get(diet, "")

def render_featured(recipe):
    steps_html = "".join(
        f'<li style="margin-bottom:8px;">{escape(s)}</li>' for s in recipe["steps"]
    )
    ingredients_html = "".join(
        f'<li style="margin-bottom:4px;">{escape(i)}</li>' for i in recipe["ingredients"]
    )
    return f"""
    <table width="100%" cellpadding="0" cellspacing="0" style="margin-bottom:40px;">
      <tr>
        <td style="background:#fff8f0;border-radius:12px;padding:32px;border:1px solid #ffe0b2;">
          <p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:1.5px;color:#e67e22;text-transform:uppercase;">⭐ Featured Recipe</p>
          <h2 style="margin:0 0 8px;font-size:28px;color:#2c2c2c;">{escape(recipe['name'])}</h2>
          <p style="margin:0 0 16px;color:#666;font-size:14px;">
            {diet_emoji(recipe['diet'])} {escape(recipe['cuisine'])} &nbsp;·&nbsp;
            {difficulty_badge(recipe['difficulty'])} &nbsp;·&nbsp;
            🕐 {recipe['prep_time'] + recipe['cook_time']} min &nbsp;·&nbsp;
            {stars(recipe['rating'])} {recipe['rating']}
          </p>
          <p style="margin:0 0 24px;font-size:16px;line-height:1.7;color:#444;">{escape(recipe['description'])}</p>

          <table width="100%" cellpadding="0" cellspacing="0">
            <tr>
              <td width="45%" valign="top" style="padding-right:24px;">
                <h3 style="margin:0 0 12px;font-size:15px;color:#e67e22;text-transform:uppercase;letter-spacing:1px;">Ingredients</h3>
                <ul style="margin:0;padding-left:18px;color:#444;font-size:14px;line-height:1.6;">
                  {ingredients_html}
                </ul>
              </td>
              <td width="55%" valign="top">
                <h3 style="margin:0 0 12px;font-size:15px;color:#e67e22;text-transform:uppercase;letter-spacing:1px;">Steps</h3>
                <ol style="margin:0;padding-left:18px;color:#444;font-size:14px;line-height:1.6;">
                  {steps_html}
                </ol>
              </td>
            </tr>
          </table>
        </td>
      </tr>
    </table>
    """

def render_roundup_card(recipe):
    return f"""
    <td width="33%" valign="top" style="padding:0 8px 16px;">
      <div style="background:#fff;border-radius:10px;border:1px solid #eee;padding:20px;height:100%;">
        <p style="margin:0 0 4px;font-size:11px;color:#aaa;text-transform:uppercase;letter-spacing:1px;">{escape(recipe['cuisine'])} {diet_emoji(recipe['diet'])}</p>
        <h3 style="margin:0 0 8px;font-size:16px;color:#2c2c2c;">{escape(recipe['name'])}</h3>
        <p style="margin:0 0 10px;font-size:13px;color:#666;line-height:1.5;">{escape(recipe['description'][:100])}…</p>
        <p style="margin:0;font-size:12px;color:#888;">🕐 {recipe['prep_time'] + recipe['cook_time']} min &nbsp; {stars(recipe['rating'])}</p>
      </div>
    </td>
    """

def render_seasonal(recipes, season):
    if not recipes:
        return ""
    cards = "".join(
        f'<li style="margin-bottom:12px;font-size:14px;color:#444;">'
        f'<strong>{escape(r["name"])}</strong> — {escape(r["description"][:80])}…'
        f'</li>'
        for r in recipes
    )
    season_emoji = {"spring": "🌸", "summer": "☀️", "autumn": "🍂", "winter": "❄️"}.get(season, "🌿")
    return f"""
    <table width="100%" cellpadding="0" cellspacing="0" style="margin-bottom:40px;">
      <tr>
        <td style="background:#f0faf4;border-radius:12px;padding:28px;border:1px solid #c8e6c9;">
          <p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:1.5px;color:#27ae60;text-transform:uppercase;">{season_emoji} Seasonal Picks — {season.capitalize()}</p>
          <ul style="margin:0;padding-left:18px;line-height:1.8;">
            {cards}
          </ul>
        </td>
      </tr>
    </table>
    """

def render_tip(tip_title, tip_body):
    return f"""
    <table width="100%" cellpadding="0" cellspacing="0" style="margin-bottom:40px;">
      <tr>
        <td style="background:#fef9e7;border-radius:12px;padding:28px;border:1px solid #fdebd0;">
          <p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:1.5px;color:#d68910;text-transform:uppercase;">💡 Cooking Tip of the Week</p>
          <h3 style="margin:0 0 8px;font-size:18px;color:#2c2c2c;">{tip_title}</h3>
          <p style="margin:0;font-size:14px;color:#555;line-height:1.7;">{tip_body}</p>
        </td>
      </tr>
    </table>
    """

def generate_newsletter(recipes):
    today = date.today()
    issue_date = today.strftime("%B %d, %Y")
    season = current_season()

    # Featured: highest rated or marked featured
    featured_candidates = [r for r in recipes if r.get("featured")]
    featured = max(featured_candidates or recipes, key=lambda r: r["rating"])

    # Roundup: 3 non-featured recipes sorted by rating
    roundup = sorted([r for r in recipes if r["id"] != featured["id"]], key=lambda r: -r["rating"])[:3]

    # Seasonal picks
    seasonal = [r for r in recipes if r.get("seasonal") == season]

    # Tip: rotate by ISO calendar week so it changes weekly but is consistent within a week
    tip_index = date.today().isocalendar()[1] % len(COOKING_TIPS)
    tip_title, tip_body = COOKING_TIPS[tip_index]

    roundup_cells = "".join(render_roundup_card(r) for r in roundup)

    roundup_section = f"""
    <table width="100%" cellpadding="0" cellspacing="0" style="margin-bottom:40px;">
      <tr>
        <td>
          <p style="margin:0 0 16px;font-size:12px;font-weight:700;letter-spacing:1.5px;color:#8e44ad;text-transform:uppercase;">📋 Recipe Roundup</p>
          <table width="100%" cellpadding="0" cellspacing="0">
            <tr>
              {roundup_cells}
            </tr>
          </table>
        </td>
      </tr>
    </table>
    """

    seasonal_section = render_seasonal(seasonal, season) if (seasonal and season) else ""
    tip_section = render_tip(tip_title, tip_body)
    featured_section = render_featured(featured)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>RecipeHub Newsletter — {issue_date}</title>
</head>
<body style="margin:0;padding:0;background:#f5f5f5;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;">

  <!-- Wrapper -->
  <table width="100%" cellpadding="0" cellspacing="0" style="background:#f5f5f5;padding:32px 0;">
    <tr>
      <td align="center">
        <table width="640" cellpadding="0" cellspacing="0" style="max-width:640px;width:100%;">

          <!-- Header -->
          <tr>
            <td style="background:#e67e22;border-radius:12px 12px 0 0;padding:32px 40px;text-align:center;">
              <h1 style="margin:0;color:#fff;font-size:32px;letter-spacing:-0.5px;">🍽 RecipeHub</h1>
              <p style="margin:8px 0 0;color:#ffe0b2;font-size:14px;">Your weekly dose of delicious — {issue_date}</p>
            </td>
          </tr>

          <!-- Body -->
          <tr>
            <td style="background:#fafafa;padding:40px;border-left:1px solid #eee;border-right:1px solid #eee;">

              {featured_section}
              {roundup_section}
              {seasonal_section}
              {tip_section}

            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="background:#2c2c2c;border-radius:0 0 12px 12px;padding:24px 40px;text-align:center;">
              <p style="margin:0;color:#aaa;font-size:12px;">
                RecipeHub Newsletter · Generated {issue_date}<br>
                You're receiving this because you subscribed to RecipeHub.<br>
                <span style="color:#e67e22;">Unsubscribe</span> · <span style="color:#e67e22;">View in browser</span>
              </p>
            </td>
          </tr>

        </table>
      </td>
    </tr>
  </table>

</body>
</html>"""
    return html


if __name__ == "__main__":
    if not CATALOG_PATH.exists():
        print(f"❌ Catalog not found: {CATALOG_PATH}", file=sys.stderr)
        sys.exit(1)

    try:
        with open(CATALOG_PATH) as f:
            recipes = json.load(f)
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON in catalog: {e}", file=sys.stderr)
        sys.exit(1)

    if not recipes:
        print("❌ Catalog is empty — nothing to generate.", file=sys.stderr)
        sys.exit(1)

    html = generate_newsletter(recipes)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w") as f:
        f.write(html)

    print(f"✅ Newsletter generated: {OUTPUT_PATH}")
