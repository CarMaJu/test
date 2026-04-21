/* =====================================================
   Fork & Share — main.js
   Loads catalog.json, renders recipe cards, handles
   search and filter interactions, and opens a modal
   with full recipe details.
   ===================================================== */

// Recipes are embedded directly so the site works without a local server.
// Run generate_newsletter.py or update this array when catalog.json changes.
const EMBEDDED_RECIPES = [{"id": "r001", "name": "Pasta Carbonara", "cuisine": "Italian", "diet": "omnivore", "difficulty": "medium", "prep_time": 10, "cook_time": 20, "servings": 2, "rating": 4.8, "tags": ["pasta", "quick", "comfort food"], "featured": true, "seasonal": null, "date_added": "2026-01-10", "image": "pasta-carbonara.jpg", "description": "A Roman classic made with eggs, Pecorino Romano, guanciale, and black pepper. No cream — ever.", "ingredients": ["200g spaghetti", "100g guanciale or pancetta", "2 large eggs + 1 yolk", "50g Pecorino Romano, grated", "Freshly ground black pepper", "Salt"], "steps": ["Boil salted water and cook spaghetti until al dente.", "Fry guanciale in a pan over medium heat until crispy. Remove from heat.", "Whisk eggs, yolk, and Pecorino in a bowl. Season with pepper.", "Reserve a cup of pasta water. Drain pasta and add to the guanciale pan.", "Off the heat, pour egg mixture over pasta, tossing quickly with pasta water to create a creamy sauce.", "Serve immediately with extra Pecorino and black pepper."]}, {"id": "r002", "name": "Black Bean Tacos", "cuisine": "Mexican", "diet": "vegan", "difficulty": "easy", "prep_time": 15, "cook_time": 10, "servings": 4, "rating": 4.5, "tags": ["tacos", "vegan", "weeknight"], "featured": false, "seasonal": null, "date_added": "2026-01-18", "image": "black-bean-tacos.jpg", "description": "Smoky spiced black beans in warm corn tortillas topped with avocado, salsa, and lime. Ready in 25 minutes.", "ingredients": ["2 cans black beans, drained", "1 tsp cumin", "1 tsp smoked paprika", "1 clove garlic, minced", "8 small corn tortillas", "1 avocado, sliced", "Fresh salsa", "Juice of 1 lime", "Fresh coriander"], "steps": ["Heat oil in a pan, sauté garlic for 1 minute.", "Add beans, cumin, and paprika. Cook 5 minutes, mashing slightly.", "Warm tortillas in a dry pan or directly on a gas flame.", "Fill tortillas with beans, avocado, and salsa.", "Squeeze lime juice over and finish with coriander."]}, {"id": "r003", "name": "Thai Green Curry", "cuisine": "Thai", "diet": "vegan", "difficulty": "medium", "prep_time": 15, "cook_time": 25, "servings": 4, "rating": 4.7, "tags": ["curry", "vegan", "spicy", "comfort food"], "featured": false, "seasonal": null, "date_added": "2026-02-03", "image": "thai-green-curry.jpg", "description": "Fragrant coconut milk curry with green curry paste, tofu, courgette, and fresh basil. Serve over jasmine rice.", "ingredients": ["400ml coconut milk", "2 tbsp green curry paste", "300g firm tofu, cubed", "1 courgette, sliced", "1 red pepper, sliced", "1 tbsp soy sauce", "1 tsp sugar", "Handful of fresh Thai basil", "Jasmine rice to serve"], "steps": ["Heat a tbsp of oil in a wok. Fry curry paste for 2 minutes until fragrant.", "Pour in coconut milk and bring to a gentle simmer.", "Add tofu, courgette, and pepper. Cook for 10 minutes.", "Season with soy sauce and sugar.", "Stir in Thai basil just before serving.", "Serve over jasmine rice."]}, {"id": "r004", "name": "Classic Banana Bread", "cuisine": "American", "diet": "vegetarian", "difficulty": "easy", "prep_time": 10, "cook_time": 55, "servings": 8, "rating": 4.6, "tags": ["baking", "breakfast", "sweet"], "featured": false, "seasonal": null, "date_added": "2026-02-14", "image": "banana-bread.jpg", "description": "Moist, golden banana bread made with overripe bananas and a hint of vanilla. The perfect way to use up ripe bananas.", "ingredients": ["3 very ripe bananas, mashed", "75g butter, melted", "150g sugar", "1 egg, beaten", "1 tsp vanilla extract", "1 tsp baking soda", "Pinch of salt", "190g plain flour"], "steps": ["Preheat oven to 175°C. Grease a loaf tin.", "Mix melted butter into mashed bananas.", "Stir in sugar, egg, and vanilla.", "Add baking soda and salt, then fold in flour until just combined.", "Pour into tin and bake for 55–60 minutes until a skewer comes out clean.", "Cool in tin for 10 minutes before turning out."]}, {"id": "r005", "name": "Shakshuka", "cuisine": "Middle Eastern", "diet": "vegetarian", "difficulty": "easy", "prep_time": 10, "cook_time": 20, "servings": 2, "rating": 4.9, "tags": ["eggs", "breakfast", "one-pan", "quick"], "featured": true, "seasonal": null, "date_added": "2026-02-28", "image": "shakshuka.jpg", "description": "Eggs poached in a spiced tomato and pepper sauce. A one-pan wonder ready in 30 minutes — perfect for brunch.", "ingredients": ["400g canned crushed tomatoes", "1 red pepper, diced", "1 onion, diced", "2 cloves garlic, minced", "1 tsp cumin", "1 tsp smoked paprika", "½ tsp chilli flakes", "4 eggs", "Fresh parsley", "Crusty bread to serve"], "steps": ["Heat oil in a wide pan. Sauté onion and pepper for 5 minutes.", "Add garlic, cumin, paprika, and chilli. Cook 1 minute.", "Pour in tomatoes. Simmer 10 minutes, season well.", "Make 4 wells in the sauce. Crack an egg into each.", "Cover and cook 5–7 minutes until whites are set but yolks still runny.", "Scatter parsley over and serve with crusty bread."]}, {"id": "r006", "name": "Chicken Stir-Fry", "cuisine": "Asian", "diet": "omnivore", "difficulty": "easy", "prep_time": 15, "cook_time": 10, "servings": 2, "rating": 4.4, "tags": ["quick", "weeknight", "high-protein"], "featured": false, "seasonal": null, "date_added": "2026-03-05", "image": "chicken-stir-fry.jpg", "description": "Tender chicken strips with crunchy vegetables in a ginger-soy glaze. On the table in 25 minutes.", "ingredients": ["300g chicken breast, sliced thin", "2 tbsp soy sauce", "1 tbsp oyster sauce", "1 tsp sesame oil", "1 tsp fresh ginger, grated", "2 cloves garlic, minced", "1 head broccoli, in florets", "1 carrot, julienned", "2 spring onions, sliced", "Sesame seeds to garnish", "Cooked rice or noodles to serve"], "steps": ["Mix soy sauce, oyster sauce, sesame oil, ginger, and garlic in a bowl. Toss chicken in half the sauce.", "Heat wok over high heat until smoking. Add chicken and stir-fry 4 minutes. Remove.", "Add broccoli and carrot to wok. Stir-fry 3 minutes.", "Return chicken, add remaining sauce. Toss everything together 1 minute.", "Garnish with spring onions and sesame seeds. Serve over rice or noodles."]}, {"id": "r007", "name": "Lemon Tart", "cuisine": "French", "diet": "vegetarian", "difficulty": "hard", "prep_time": 30, "cook_time": 45, "servings": 8, "rating": 4.9, "tags": ["baking", "dessert", "citrus"], "featured": false, "seasonal": "spring", "date_added": "2026-03-20", "image": "lemon-tart.jpg", "description": "A buttery shortcrust shell filled with silky, tangy lemon curd. Elegant and worth every minute.", "ingredients": ["For pastry: 200g plain flour, 100g cold butter, 50g icing sugar, 1 egg yolk", "For curd: 4 eggs, 200g sugar, 150ml lemon juice (about 4 lemons), zest of 2 lemons, 100g butter"], "steps": ["Blitz flour, butter, and icing sugar until breadcrumb-like. Add yolk and 1 tbsp cold water. Form a disc, chill 30 min.", "Roll out pastry, line a 23cm tart tin, prick base. Blind bake at 180°C for 15 min, then 10 min uncovered.", "Whisk eggs, sugar, lemon juice, and zest in a saucepan over low heat.", "Add butter piece by piece, stirring until thickened (about 10 min). Do not boil.", "Pour curd into shell. Bake at 150°C for 15 min until just set.", "Cool completely before slicing. Dust with icing sugar to serve."]}];

// ---- State ----
let allRecipes = [];
let activeFilters = { diet: 'all', difficulty: 'all' };
let searchQuery = '';

// ---- Helpers ----
function stars(rating) {
  const full = Math.floor(rating);
  const half = rating - full >= 0.5;
  return '★'.repeat(full) + (half ? '½' : '') + '☆'.repeat(5 - full - (half ? 1 : 0));
}

function dietEmoji(diet) {
  return { vegan: '🌱', vegetarian: '🥦', omnivore: '🍗' }[diet] || '';
}

function cuisineEmoji(cuisine) {
  const map = {
    Italian: '🍝', Mexican: '🌮', Thai: '🌶️', American: '🧁',
    'Middle Eastern': '🥚', Asian: '🥢', French: '🥐',
  };
  return map[cuisine] || '🍽';
}

// ---- Render ----
function renderCard(recipe) {
  const card = document.createElement('article');
  card.className = 'recipe-card';
  card.dataset.id = recipe.id;

  const totalTime = recipe.prep_time + recipe.cook_time;
  const featuredBadge = recipe.featured
    ? '<span class="badge--featured">⭐ Featured</span>' : '';
  const diffBadge = `<span class="badge--difficulty badge--${recipe.difficulty}">${recipe.difficulty}</span>`;

  card.innerHTML = `
    <div class="recipe-card__image-wrap">
      <span>${cuisineEmoji(recipe.cuisine)}</span>
      <div class="recipe-card__badges">${featuredBadge}${diffBadge}</div>
    </div>
    <div class="recipe-card__body">
      <h2 class="recipe-card__title">${recipe.name}</h2>
      <div class="recipe-card__meta">
        <span>${dietEmoji(recipe.diet)} ${recipe.cuisine}</span>
        <span>🕐 ${totalTime} min</span>
        <span>👥 ${recipe.servings} servings</span>
      </div>
      <p class="recipe-card__description">${recipe.description}</p>
      <div class="recipe-card__tags">
        ${recipe.tags.map(t => `<span class="tag">${t}</span>`).join('')}
      </div>
    </div>
    <div class="recipe-card__footer">
      <span class="recipe-card__rating">${stars(recipe.rating)} ${recipe.rating}</span>
      <button class="btn-view" data-id="${recipe.id}">View Recipe</button>
    </div>
  `;

  card.querySelector('.btn-view').addEventListener('click', () => openModal(recipe));
  return card;
}

function renderGrid(recipes) {
  const grid = document.getElementById('recipe-grid');
  const empty = document.getElementById('empty-state');
  grid.innerHTML = '';

  if (recipes.length === 0) {
    empty.style.display = 'block';
    return;
  }
  empty.style.display = 'none';
  recipes.forEach(r => grid.appendChild(renderCard(r)));
}

// ---- Filter & Search ----
function applyFilters() {
  let results = allRecipes;

  if (searchQuery) {
    const q = searchQuery.toLowerCase();
    results = results.filter(r =>
      r.name.toLowerCase().includes(q) ||
      r.description.toLowerCase().includes(q) ||
      r.cuisine.toLowerCase().includes(q) ||
      r.tags.some(t => t.toLowerCase().includes(q))
    );
  }

  if (activeFilters.diet !== 'all') {
    results = results.filter(r => r.diet === activeFilters.diet);
  }

  if (activeFilters.difficulty !== 'all') {
    results = results.filter(r => r.difficulty === activeFilters.difficulty);
  }

  renderGrid(results);
}

// ---- Modal ----
function openModal(recipe) {
  const overlay = document.getElementById('modal-overlay');
  const totalTime = recipe.prep_time + recipe.cook_time;

  document.getElementById('modal-title').textContent = recipe.name;
  document.getElementById('modal-meta').innerHTML = `
    <span>${dietEmoji(recipe.diet)} ${recipe.cuisine}</span>
    <span class="badge--difficulty badge--${recipe.difficulty}">${recipe.difficulty}</span>
    <span>🕐 Prep ${recipe.prep_time} min · Cook ${recipe.cook_time} min · Total ${totalTime} min</span>
    <span>👥 ${recipe.servings} servings</span>
    <span>${stars(recipe.rating)} ${recipe.rating}</span>
  `;
  document.getElementById('modal-description').textContent = recipe.description;
  document.getElementById('modal-ingredients').innerHTML =
    recipe.ingredients.map(i => `<li>${i}</li>`).join('');
  document.getElementById('modal-steps').innerHTML =
    recipe.steps.map(s => `<li>${s}</li>`).join('');

  overlay.classList.add('open');
  document.body.style.overflow = 'hidden';
}

function closeModal() {
  document.getElementById('modal-overlay').classList.remove('open');
  document.body.style.overflow = '';
}

// ---- Filters UI ----
function buildFilters() {
  const container = document.querySelector('.filters-inner');

  // Search
  const searchInput = document.createElement('input');
  searchInput.type = 'search';
  searchInput.className = 'search-input';
  searchInput.placeholder = '🔍 Search recipes…';
  searchInput.addEventListener('input', e => {
    searchQuery = e.target.value.trim();
    applyFilters();
  });
  container.appendChild(searchInput);

  // Diet filter
  const diets = ['all', 'vegan', 'vegetarian', 'omnivore'];
  const dietGroup = document.createElement('div');
  dietGroup.className = 'filter-group';
  dietGroup.innerHTML = '<span class="filter-label">Diet</span>';
  diets.forEach(diet => {
    const btn = document.createElement('button');
    btn.className = 'filter-btn' + (diet === 'all' ? ' active' : '');
    btn.textContent = diet === 'all' ? 'All' : diet.charAt(0).toUpperCase() + diet.slice(1);
    btn.dataset.filter = 'diet';
    btn.dataset.value = diet;
    btn.addEventListener('click', () => {
      dietGroup.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      activeFilters.diet = diet;
      applyFilters();
    });
    dietGroup.appendChild(btn);
  });
  container.appendChild(dietGroup);

  // Difficulty filter
  const difficulties = ['all', 'easy', 'medium', 'hard'];
  const diffGroup = document.createElement('div');
  diffGroup.className = 'filter-group';
  diffGroup.innerHTML = '<span class="filter-label">Difficulty</span>';
  difficulties.forEach(diff => {
    const btn = document.createElement('button');
    btn.className = 'filter-btn' + (diff === 'all' ? ' active' : '');
    btn.textContent = diff === 'all' ? 'All' : diff.charAt(0).toUpperCase() + diff.slice(1);
    btn.addEventListener('click', () => {
      diffGroup.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      activeFilters.difficulty = diff;
      applyFilters();
    });
    diffGroup.appendChild(btn);
  });
  container.appendChild(diffGroup);
}

// ---- Modal HTML ----
function injectModal() {
  const overlay = document.createElement('div');
  overlay.className = 'modal-overlay';
  overlay.id = 'modal-overlay';
  overlay.innerHTML = `
    <div class="modal" role="dialog" aria-modal="true" aria-labelledby="modal-title">
      <div class="modal__header">
        <h2 class="modal__title" id="modal-title"></h2>
        <button class="modal__close" aria-label="Close">&times;</button>
      </div>
      <div class="modal__body">
        <div class="modal__meta" id="modal-meta"></div>
        <p id="modal-description" style="color:var(--color-text-muted);font-size:.95rem;line-height:1.6;"></p>
        <p class="modal__section-title">Ingredients</p>
        <ul id="modal-ingredients"></ul>
        <p class="modal__section-title">Steps</p>
        <ol id="modal-steps"></ol>
      </div>
    </div>
  `;
  overlay.addEventListener('click', e => { if (e.target === overlay) closeModal(); });
  overlay.querySelector('.modal__close').addEventListener('click', closeModal);
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closeModal(); });
  document.body.appendChild(overlay);
}

// ---- Init ----
async function init() {
  // Try fetch first (works when served via http://), fall back to embedded data
  try {
    const res = await fetch('./recipes/catalog.json');
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    allRecipes = await res.json();
  } catch (_) {
    // File:// protocol or network error — use embedded data
    allRecipes = EMBEDDED_RECIPES;
  }

  injectModal();
  buildFilters();
  renderGrid(allRecipes);
}

document.addEventListener('DOMContentLoaded', init);
