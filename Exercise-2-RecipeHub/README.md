# Exercise 2 — Community Recipe Hub

## Overview

Build and progressively deploy a community recipe website for **SAIC Fork & Share** (feel free to rename it or ask Cowork to do it for you). You will go from a local HTML template to a live URL with working search and filters, using Cowork at every step.

This exercise covers the full pipeline: local development, cloud deployment, client-side interactivity, scheduled automation, and mobile dispatch.

---

## Project Structure

```
Exercise-2-RecipeHub/
├── index.html              # Base storefront template (incomplete by design)
├── style.css               # Base stylesheet (incomplete by design)
├── main.js                 # Created by Cowork in Phase 2 — renders the recipe grid
├── recipes/
│   └── catalog.json        # Recipe data — your single source of truth
├── images/
│   └── .gitkeep            # Drop recipe images here
├── newsletter/             # Created by Cowork in Phase 3
│   └── weekly-[date].html  # Generated newsletter files
├── tasks/
│   ├── phase0-setup.md
│   ├── phase1-environment.md
│   ├── phase2-core.md
│   ├── phase3-schedule.md
│   └── phase4-mobile.md
└── README.md
```

---

## Phase Overview

| Phase | Time | Goal |
|---|---|---|
| Phase 0 | 10 min | Configure Cowork preferences and confirm the catalog |
| Phase 1 | 20 min | Install skills, Vercel connector, and plugins |
| Phase 2 Easy | ~20 min | Render all recipe cards from JSON with full styling |
| Phase 2 Medium | ~20 min | Enhance with detail pages, shopping list, sorting, etc. |
| Phase 2 Hard | ~15 min | Deploy live to Vercel |
| Phase 2 Bonus | ~25 min | Add search and multi-filter |
| Phase 3 | 20 min | Schedule a weekly Recipe of the Week newsletter |
| Phase 4 | 10 min | Add a new recipe from your phone and redeploy |

---

## Getting Started

Open this folder as a Cowork project, then follow the task files in `/tasks/` in order, starting with `phase0-setup.md`.

---

## Tips for Getting the Best Results

**Be specific with Cowork.** Instead of "make the cards look nice", say "style the recipe cards with a white background, 12px rounded corners, a soft shadow, and a hover lift. Use the CSS variables already defined in style.css."

**Give Cowork context, not just commands.** Mention the goal: "I want users to filter recipes by diet and difficulty without reloading the page" gives Cowork enough to make smart decisions about state management and DOM updates.

**Read the output before moving on.** After each task, open the file Cowork created or edited and verify it matches your intent. Catching a misunderstanding early saves time.

**Use the catalog as the single source of truth.** Never hardcode recipe data in HTML or JavaScript. Always drive the UI from `recipes/catalog.json` so that adding a recipe in Phase 4 works without touching templates.

**Search and filter tip.** For the Phase 2 Bonus task, describe the filtering behaviour you want in plain language. Cowork will figure out the implementation details.

**Newsletter tip.** For Phase 3, specify the output format clearly: "HTML email, single file, inline styles, max 600px wide." Email clients strip external stylesheets, so inline styles are essential. HTML email is reccomended but not mandatory: for exercise purpose, a simple mail could also be planned.

**Mobile tip.** For Phase 4, keep the dispatch message structured with commas separating each field. Cowork will parse it more reliably than free-form text. Example: `add recipe: Mango Sticky Rice, Thai, vegan, easy, 10min prep / 20min cook, Sweet glutinous rice with coconut cream.`

**Finished early?** You can either go deeper on your current exercise (try more Medium options, polish the design, add pages) or switch to Exercise 1 (E-commerce) for a different challenge.
