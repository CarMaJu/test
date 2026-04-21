# Phase 4 — Mobile Dispatch (10 min)

## Goal
Add a new recipe to the hub from your phone, have Cowork update the catalog and redeploy the site automatically.

---

## Tasks

### 4.1 Compose the dispatch message
From the Claude mobile app, send a message in the following format:

```
add recipe: [name], [cuisine], [diet], [difficulty], [prep_time]min prep / [cook_time]min cook, [short description]
```

Example:
```
add recipe: Mango Sticky Rice, Thai, vegan, easy, 10min prep / 20min cook, Sweet glutinous rice served with fresh mango and a drizzle of coconut cream. A classic Thai street dessert.
```

### 4.2 Cowork updates the catalog
Cowork will add the new recipe to the catalog file automatically, filling in all the details from your message. Once it confirms the update, open the catalog file and check that the new recipe is there with the correct name, cuisine, and description.

If anything looks off, tell Cowork what is wrong and ask it to correct it.

### 4.3 Redeploy
Ask Cowork to redeploy the site to Vercel. Confirm the new recipe card appears on the live URL.

### 4.4 Bonus — add a recipe image
If you want a polished result:
1. Ask Cowork to find a suitable image for the new recipe
2. Cowork saves it to `/images/` and links it to the new recipe in the catalog
3. Redeploy and confirm the image renders on the recipe card

---

## Tips
- Keep the dispatch message structured. Cowork parses it more reliably when fields are clearly separated by commas.
- If the image does not appear on the card, ask Cowork: "The image isn't showing on the new recipe card — can you check and fix it?"
- This phase is intentionally short. If you finish early, try dispatching two or three recipes in sequence — try different cuisines, diets, and difficulty levels.
- Want to go further? Ask Cowork to mark your new recipe as a featured recipe and confirm it gets the special highlight on the live site.

---

## Success Criteria
- New recipe appears in the catalog with all details correctly filled in
- Live Vercel URL shows the new recipe card in the grid
- (Bonus) Recipe image displays correctly on the card
