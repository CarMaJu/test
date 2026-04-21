# Phase 2 -- Core Tasks (60 min)

Tasks increase in difficulty. Complete them in order.

---

## Easy -- Recipe Card Listing Page

**Goal:** Turn `index.html` into a fully rendered, styled recipe hub driven by `recipes/catalog.json`.

**Your task:**
You are going to ask Cowork to bring the page to life -- it will read the recipe data and build the visual cards for you. You do not need to write any code yourself.

Here is a prompt you can use as-is, or rewrite in your own words:

> "Look at the recipes in recipes/catalog.json and make them appear on the page as a grid of cards. Each card should show the recipe name, what cuisine it is, how long it takes to prepare and cook, how difficult it is, and a short description. Recipes that are marked as featured should stand out visually. Difficulty should be colour-coded: green for easy, orange for medium, red for hard. Use the existing style.css file for all the styling."

Feel free to be more specific about how you want the cards to look. For example:
- "Make the cards feel warm and inviting, like a cookbook"
- "I want a clean, minimal style, lots of white space"
- "Show the rating as stars, not a number"

The more you describe what you want, the closer Cowork will get on the first try.

Once Cowork is done, open `index.html` in your browser and check:
- All 7 recipes appear as cards
- Featured recipes (Pasta Carbonara and Shakshuka) are highlighted
- Difficulty colours are applied correctly

**Before moving on**, spend 2-3 minutes refining the look. Try prompts like "change the font to something more modern" or "make the header background darker" or "add more spacing between the cards". Learning to iterate with Cowork is as important as the first result.

---

## Medium -- Enhance Your Recipe Hub

**Goal:** Make the recipe hub richer and more interactive before deploying it live.

Pick **two or more** of the following (or propose your own ideas to Cowork):

- **Shopping list:** Add a checkbox to each recipe card. A sticky footer appears when recipes are checked, showing a merged ingredient list ready to copy or print
- **Recipe detail view:** Create a separate page that shows a single recipe in full (all steps, full ingredient list), linked from each card
- **Dark mode:** Add a toggle in the header that switches the site between light and dark themes
- **Nutrition estimate:** Ask Cowork to add a rough calorie estimate for each recipe based on its ingredients, displayed on the card or detail page
- **"About the Community" page:** Ask Cowork to create a second page about Fork & Share with a community story, linked from the navigation
- **Submit a Recipe page:** A static form with fields for name, cuisine, diet, difficulty, and description, styled to match the site. No backend needed, just the visual page
- **Recipe sorting:** Add a dropdown above the grid to sort recipes by rating, prep time, or alphabetically
- **Print-friendly recipe view:** Ask Cowork to make a recipe detail page that looks clean when printed (no background colours, clear layout)

**Tip:** You do not need to do everything. Pick what excites you and spend your time there. The goal is to practice giving Cowork clear descriptions of what you want.

---

## Hard -- Deploy to Vercel

**Goal:** Get a live HTTPS URL for the recipe hub so anyone can visit it.

**Your task:**
Use the Vercel connector to deploy the current state of the project. The live site should:
- Be publicly accessible via a Vercel URL
- Render the full recipe grid (not a blank page)
- Make sure the recipe data file is included in the deployment so the live site can read it

**Tip:** If the live site shows a blank page instead of recipes, ask Cowork: "Why is the catalog not loading on the deployed site?" -- it will diagnose and fix it.

After deploying, share the URL in the Cowork chat and ask:

> "Can you confirm the live site is rendering all 7 recipes?"

Open it on your phone too and check that it looks correct.

---

## Bonus -- Search and Filter -- you can skip this if time remaining is < 1h

**Goal:** Let users find recipes by keyword, cuisine, diet, and difficulty without reloading the page.

**Your task:**
Ask Cowork to add an interactive filter bar above the recipe grid. It should:
- Include a **search box** that filters by recipe name and description as you type
- Include **filter buttons** for: Cuisine (Italian, Mexican, Thai, etc.), Diet (vegan, vegetarian, omnivore), and Difficulty (easy, medium, hard)
- Show only matching cards, and display a "no results" message when nothing matches
- Allow combining filters (e.g. vegan + easy at the same time)
- Everything filters instantly without the page refreshing -- users see results appear as they click

After completing, ask:

> "Can you redeploy the updated site to Vercel so the filters are live?"

**Extra challenge:** When a filter is active, the URL updates (e.g. `?cuisine=Italian&diet=vegan`), so users can share filtered views with others.

---

## Success Criteria
- Easy: Recipe grid renders from JSON, card styling applied, featured and difficulty badges visible
- Medium: At least two enhancements are working (shopping list, detail view, extra page, etc.)
- Hard: Live Vercel URL returns the working recipe hub
- Bonus: Search and multi-filter work; empty state displays correctly
