# Phase 3 — Schedule (20 min)

## Goal
Set up a recurring automated task that generates a "Recipe of the Week" newsletter every Monday, so it is ready to share without manual effort.

---

## Tasks

### 3.1 Define the selection criteria
Decide how Cowork should pick the featured recipe each week. Options:
- Always pick the recipe with the highest rating
- Rotate through the recipes that have been marked as featured in the catalog
- Pick by season: suggest a recipe that fits the current time of year (e.g. a light salad in spring, a warm curry in winter)
- Let Cowork decide based on a prompt like: "choose a recipe that has not appeared in the last two newsletters"

Choose one approach and tell Cowork your preference before setting up the schedule.

### 3.2 Create the scheduled task
Ask Cowork to schedule a weekly task with a prompt similar to:

> "Every Monday at 9am, read recipes/catalog.json, select the recipe of the week using [your chosen criteria], and generate an email newsletter for Fork & Share. The newsletter should include: the recipe name, a short intro, the full ingredient list, and a link to view the full recipe. Save the output as newsletter/weekly-[today's date].html."

Use Cowork's **Schedule** skill to set the recurrence. Confirm the schedule is active.

### 3.3 Run the task manually
Trigger the scheduled task on demand to verify it produces a valid file. Open the output and check:
- The correct recipe was selected according to your criteria
- Ingredients match what is in the catalog
- The newsletter renders cleanly in a browser
- The file is saved to the `newsletter/` folder with today's date in the filename

### 3.4 Optional: extend the newsletter
If time allows, ask Cowork to:
- Add a "also try this week" section with one additional recipe suggestion
- Include a seasonal cooking tip at the bottom
- Generate a plain-text version alongside the newsletter for people who prefer simple emails

---

## Tips
- Tell Cowork to format the output as an email that displays correctly in Gmail and Outlook.
- Ask Cowork to create the `/newsletter/` folder if it does not exist.
- Email apps like Gmail ignore external design files, so Cowork needs to embed styles directly in the email. Mention this if the newsletter looks unstyled when you open it.
- If you want the newsletter to be sent automatically (not just generated), connect an email connector such as SendGrid or Resend and update the scheduled task prompt accordingly (pro).

---

## Success Criteria
- Schedule created and confirmed active
- Manual run produces a valid newsletter file in `/newsletter/`
- Newsletter content matches catalog data for the selected recipe
