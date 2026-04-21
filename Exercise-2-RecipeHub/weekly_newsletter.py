#!/usr/bin/env python3
"""
Fork & Share — Weekly Newsletter Generator
Runs every Monday at 9am via Cowork schedule.

Selection strategy: SEASONAL
- Picks the highest-rated recipe tagged for the current season.
- Falls back to recently added recipes if no seasonal match.
- Avoids repeating last week's featured recipe (tracked in newsletter/last_featured.txt).

Output: newsletter/weekly-YYYY-MM-DD.html  (+ plain-text version not included per user choice)
"""

import json
import sys
from datetime import date
from html import escape
from pathlib import Path

BASE        = Path(__file__).parent
CATALOG     = BASE / "recipes" / "catalog.json"
OUT_DIR     = BASE / "newsletter"
LAST_FILE   = OUT_DIR / "last_featured.txt"

# ── Season helpers ────────────────────────────────────────────────
MONTH_SEASON = {
    1:"winter",2:"winter",3:"spring",4:"spring",5:"spring",
    6:"summer",7:"summer",8:"summer",
    9:"autumn",10:"autumn",11:"autumn",12:"winter",
}
SEASON_EMOJI  = {"spring":"🌸","summer":"☀️","autumn":"🍂","winter":"❄️"}
SEASON_LABEL  = {"spring":"Spring","summer":"Summer","autumn":"Autumn","winter":"Winter"}

SEASONAL_TIPS = {
    "spring": ("Cook lighter this season", "Spring calls for bright, fresh flavours — lemon, herbs, and crisp vegetables. Keep cooking times short to let ingredients shine."),
    "summer": ("Embrace cold starts", "In summer, starting dishes cold (cold pasta salads, chilled soups) actually intensifies flavours as they develop while resting."),
    "autumn": ("Toast everything", "Autumn is the season for depth. Toast nuts, spices, and even bread before using — it adds warmth and richness to every dish."),
    "winter": ("Low and slow wins", "Winter cooking rewards patience. Braises, stews, and slow-roasted dishes develop complexity that quick cooking never achieves."),
}

def current_season():
    return MONTH_SEASON[date.today().month]

def last_featured_id():
    if LAST_FILE.exists():
        return LAST_FILE.read_text().strip()
    return None

def save_featured_id(recipe_id):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    LAST_FILE.write_text(recipe_id)

# ── Recipe selection ───────────────────────────────────────────────
def pick_featured(recipes, season, last_id):
    """
    1. Prefer recipes tagged for the current season, skip last week's pick.
    2. Fall back to highest-rated recipes not recently shown.
    3. Last resort: highest-rated overall.
    """
    seasonal = [r for r in recipes if r.get("seasonal") == season and r["id"] != last_id]
    if seasonal:
        return max(seasonal, key=lambda r: r["rating"])

    # No seasonal tag match — pick highest-rated not recently shown
    fresh = [r for r in recipes if r["id"] != last_id]
    if fresh:
        return max(fresh, key=lambda r: r["rating"])

    return max(recipes, key=lambda r: r["rating"])

def pick_also_try(recipes, featured_id, season):
    """Second pick: different diet/cuisine from featured, preferably seasonal."""
    others = [r for r in recipes if r["id"] != featured_id]
    seasonal = [r for r in others if r.get("seasonal") == season]
    pool = seasonal if seasonal else others
    return max(pool, key=lambda r: r["rating"])

# ── Formatting helpers ─────────────────────────────────────────────
def stars(rating):
    full = int(rating)
    half = rating - full >= 0.5
    return "★" * full + ("½" if half else "") + "☆" * (5 - full - (1 if half else 0))

def diet_emoji(diet):
    return {"vegan":"🌱","vegetarian":"🥦","omnivore":"🍗"}.get(diet,"")

def difficulty_badge(level):
    colors = {"easy":"#27ae60","medium":"#f39c12","hard":"#e74c3c"}
    color  = colors.get(level,"#888")
    return (f'<span style="background:{color};color:#fff;padding:2px 10px;'
            f'border-radius:12px;font-size:12px;font-weight:600;">'
            f'{level.capitalize()}</span>')

# ── HTML sections ──────────────────────────────────────────────────
def render_featured(recipe, season):
    ingredients = "".join(f'<li style="margin-bottom:4px;">{escape(i)}</li>' for i in recipe["ingredients"])
    steps       = "".join(f'<li style="margin-bottom:8px;">{escape(s)}</li>' for s in recipe["steps"])
    total       = recipe["prep_time"] + recipe["cook_time"]
    s_emoji     = SEASON_EMOJI.get(season, "🍽")
    s_label     = SEASON_LABEL.get(season, "")
    return f"""
    <table width="100%" cellpadding="0" cellspacing="0" style="margin-bottom:40px;">
      <tr>
        <td style="background:#fff8f0;border-radius:12px;padding:32px;border:1px solid #ffe0b2;">
          <p style="margin:0 0 4px;font-size:11px;font-weight:700;letter-spacing:1.5px;color:#e67e22;text-transform:uppercase;">
            {s_emoji} Recipe of the Week &mdash; {s_label}
          </p>
          <h2 style="margin:0 0 8px;font-size:28px;color:#2c2c2c;">{escape(recipe['name'])}</h2>
          <p style="margin:0 0 16px;color:#666;font-size:14px;">
            {diet_emoji(recipe['diet'])} {escape(recipe['cuisine'])} &nbsp;&middot;&nbsp;
            {difficulty_badge(recipe['difficulty'])} &nbsp;&middot;&nbsp;
            🕐 {total} min &nbsp;&middot;&nbsp;
            {stars(recipe['rating'])} {recipe['rating']}
          </p>
          <p style="margin:0 0 24px;font-size:16px;line-height:1.7;color:#444;">{escape(recipe['description'])}</p>
          <table width="100%" cellpadding="0" cellspacing="0">
            <tr>
              <td width="45%" valign="top" style="padding-right:24px;">
                <h3 style="margin:0 0 12px;font-size:14px;color:#e67e22;text-transform:uppercase;letter-spacing:1px;">Ingredients</h3>
                <ul style="margin:0;padding-left:18px;color:#444;font-size:14px;line-height:1.6;">{ingredients}</ul>
              </td>
              <td width="55%" valign="top">
                <h3 style="margin:0 0 12px;font-size:14px;color:#e67e22;text-transform:uppercase;letter-spacing:1px;">Steps</h3>
                <ol style="margin:0;padding-left:18px;color:#444;font-size:14px;line-height:1.6;">{steps}</ol>
              </td>
            </tr>
          </table>
        </td>
      </tr>
    </table>"""

def render_also_try(recipe):
    total = recipe["prep_time"] + recipe["cook_time"]
    return f"""
    <table width="100%" cellpadding="0" cellspacing="0" style="margin-bottom:40px;">
      <tr>
        <td style="background:#f3f0fa;border-radius:12px;padding:28px;border:1px solid #d7cff5;">
          <p style="margin:0 0 6px;font-size:11px;font-weight:700;letter-spacing:1.5px;color:#8e44ad;text-transform:uppercase;">🍽 Also Try This Week</p>
          <h3 style="margin:0 0 6px;font-size:20px;color:#2c2c2c;">{escape(recipe['name'])}</h3>
          <p style="margin:0 0 10px;font-size:13px;color:#888;">
            {diet_emoji(recipe['diet'])} {escape(recipe['cuisine'])} &nbsp;&middot;&nbsp;
            🕐 {total} min &nbsp;&middot;&nbsp; {stars(recipe['rating'])} {recipe['rating']}
          </p>
          <p style="margin:0;font-size:14px;color:#555;line-height:1.6;">{escape(recipe['description'])}</p>
        </td>
      </tr>
    </table>"""

def render_seasonal_tip(season):
    title, body = SEASONAL_TIPS[season]
    emoji = SEASON_EMOJI.get(season,"💡")
    return f"""
    <table width="100%" cellpadding="0" cellspacing="0" style="margin-bottom:40px;">
      <tr>
        <td style="background:#fef9e7;border-radius:12px;padding:28px;border:1px solid #fdebd0;">
          <p style="margin:0 0 6px;font-size:11px;font-weight:700;letter-spacing:1.5px;color:#d68910;text-transform:uppercase;">{emoji} Seasonal Kitchen Tip</p>
          <h3 style="margin:0 0 8px;font-size:18px;color:#2c2c2c;">{escape(title)}</h3>
          <p style="margin:0;font-size:14px;color:#555;line-height:1.7;">{escape(body)}</p>
        </td>
      </tr>
    </table>"""

# ── Full HTML ──────────────────────────────────────────────────────
def build_html(featured, also_try, season, issue_date):
    featured_html   = render_featured(featured, season)
    also_try_html   = render_also_try(also_try)
    tip_html        = render_seasonal_tip(season)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1.0">
  <title>Fork &amp; Share — Recipe of the Week {issue_date}</title>
</head>
<body style="margin:0;padding:0;background:#f5f5f5;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="background:#f5f5f5;padding:32px 0;">
    <tr><td align="center">
      <table width="640" cellpadding="0" cellspacing="0" style="max-width:640px;width:100%;">

        <!-- Header -->
        <tr>
          <td style="background:#e67e22;border-radius:12px 12px 0 0;padding:32px 40px;text-align:center;">
            <h1 style="margin:0;color:#fff;font-size:30px;letter-spacing:-0.5px;">🍴 Fork &amp; Share</h1>
            <p style="margin:8px 0 0;color:#ffe0b2;font-size:13px;">Recipe of the Week &mdash; {issue_date}</p>
          </td>
        </tr>

        <!-- Body -->
        <tr>
          <td style="background:#fafafa;padding:40px;border-left:1px solid #eee;border-right:1px solid #eee;">
            {featured_html}
            {also_try_html}
            {tip_html}
          </td>
        </tr>

        <!-- Footer -->
        <tr>
          <td style="background:#2c2c2c;border-radius:0 0 12px 12px;padding:24px 40px;text-align:center;">
            <p style="margin:0;color:#aaa;font-size:12px;">
              Fork &amp; Share Weekly &middot; Generated {issue_date}<br>
              You're receiving this because you subscribed to Fork &amp; Share.<br>
              <span style="color:#e67e22;">Unsubscribe</span> &middot; <span style="color:#e67e22;">View in browser</span>
            </p>
          </td>
        </tr>

      </table>
    </td></tr>
  </table>
</body>
</html>"""

# ── Entry point ────────────────────────────────────────────────────
if __name__ == "__main__":
    if not CATALOG.exists():
        print(f"❌ Catalog not found: {CATALOG}", file=sys.stderr)
        sys.exit(1)

    try:
        recipes = json.loads(CATALOG.read_text())
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON: {e}", file=sys.stderr)
        sys.exit(1)

    if not recipes:
        print("❌ Catalog is empty.", file=sys.stderr)
        sys.exit(1)

    today    = date.today()
    season   = current_season()
    last_id  = last_featured_id()

    featured = pick_featured(recipes, season, last_id)
    also_try = pick_also_try(recipes, featured["id"], season)

    html      = build_html(featured, also_try, season, today.strftime("%B %d, %Y"))
    out_file  = OUT_DIR / f"weekly-{today.isoformat()}.html"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_file.write_text(html)
    save_featured_id(featured["id"])

    print(f"✅ Newsletter generated: {out_file}")
    print(f"   Featured : {featured['name']} ({season})")
    print(f"   Also try : {also_try['name']}")
