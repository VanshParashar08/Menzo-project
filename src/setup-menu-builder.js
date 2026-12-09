import { FALLBACK_DEFAULT_IMAGE } from './services/imageProvider.js';
import { createMenuItem, publishRestaurantMenu, saveRestaurantMenuItems } from './services/dishLibraryService.js';

// Polished local imagery for the example menu used during demos. Restaurant-uploaded
// images always take priority over these defaults.
const STOCK_DISH_IMAGES = {
  'masala dosa': '/images/dishes/masala_dosa.jpg',
  'paneer tikka': '/images/dishes/paneer_tikka.jpg',
  'butter chicken': '/images/dishes/butter_chicken.jpg',
  'gulab jamun': '/images/dishes/gulab_jamun.jpg',
  'mango lassi': '/images/dishes/nimbu_pani.jpg',
  'cold coffee': '/images/dishes/cold_coffee.jpg',
  'chicken biryani': '/images/dishes/chicken_biryani.jpg',
  'palak paneer': '/images/dishes/palak_paneer.jpg'
};

document.addEventListener('DOMContentLoaded', () => {
  const selectedDishes = new Map();
  const migrationKey = 'menzo_custom_menu_builder_v1';
  const restaurantName = localStorage.getItem('menzo_restaurant_name') || 'My Restaurant';
  // Public menu lookup is keyed by restaurant name, so save the builder output
  // under the same key used by menu.html.
  const restaurantId = restaurantName;
  let selectedImage = null;
  let activeCategory = 'All';

  const form = document.getElementById('custom-menu-form');
  const photoInput = document.getElementById('dish-photo-input');
  const preview = document.getElementById('dish-photo-preview');
  const placeholder = document.getElementById('dish-photo-placeholder');
  const list = document.getElementById('custom-dishes-list');
  const tabs = document.getElementById('menu-category-tabs');
  const count = document.getElementById('menu-dish-count');
  const summary = document.getElementById('nav-selection-summary');
  const next = document.getElementById('btn-next-preview');
  const toast = document.getElementById('setup-toast');

  document.getElementById('header-rest-name').textContent = restaurantName;
  document.getElementById('user-avatar-initial').textContent = restaurantName.trim().charAt(0).toUpperCase() || 'R';

  // The old experience seeded a catalog automatically. Start the new custom builder empty once.
  if (!localStorage.getItem(migrationKey)) {
    localStorage.removeItem('menzo_selected_dishes');
    localStorage.setItem(migrationKey, 'true');
  }
  try {
    const saved = JSON.parse(localStorage.getItem('menzo_selected_dishes') || '[]');
    if (Array.isArray(saved)) saved.forEach(dish => selectedDishes.set(dish.id, dish));
  } catch { /* Start with an empty menu if saved data is invalid. */ }

  // Upgrade older demo entries that used the generic placeholder image.
  let upgradedDemoImages = false;
  selectedDishes.forEach(dish => {
    const stockImage = STOCK_DISH_IMAGES[dish.name?.toLowerCase()];
    const hasRestaurantPhoto = dish.imageSource === 'restaurant';
    if (stockImage && !hasRestaurantPhoto) {
      dish.img = stockImage;
      dish.imageUrl = stockImage;
      dish.imageSource = 'stock';
      upgradedDemoImages = true;
    }
  });

  function notify(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add('show');
    window.setTimeout(() => toast.classList.remove('show'), 2600);
  }

  function persist() {
    const dishes = [...selectedDishes.values()];
    localStorage.setItem('menzo_selected_dishes', JSON.stringify(dishes));
    saveRestaurantMenuItems(restaurantId, dishes);
    publishRestaurantMenu(restaurantName, dishes).catch(error => {
      console.warn('[MenuBuilder] Menu saved locally, but cloud publishing failed:', error);
    });
    summary.textContent = `${dishes.length} ${dishes.length === 1 ? 'dish' : 'dishes'} added`;
    count.textContent = `${dishes.length} ${dishes.length === 1 ? 'dish' : 'dishes'}`;
  }

  function render() {
    const dishes = [...selectedDishes.values()];
    const categories = [...new Set(dishes.map(d => d.category))];
    tabs.innerHTML = ['All', ...categories].map(category => `<button type="button" class="menu-category-tab ${category === activeCategory ? 'active' : ''}" data-category="${category}">${category}</button>`).join('');
    const shown = activeCategory === 'All' ? dishes : dishes.filter(d => d.category === activeCategory);
    list.innerHTML = shown.length ? shown.map(dish => `
      <article class="custom-dish-card">
        <img src="${dish.img || dish.imageUrl || FALLBACK_DEFAULT_IMAGE}" alt="${dish.name}" onerror="this.src='${FALLBACK_DEFAULT_IMAGE}'" />
        <div class="custom-dish-details"><h3>${dish.name}</h3><p>${dish.category} · ${dish.serving || '1 serving'} · ${dish.isVeg !== false ? 'Veg' : 'Non-veg'}</p><strong>₹${dish.price}</strong></div>
        <button type="button" class="remove-custom-dish" data-id="${dish.id}" aria-label="Remove ${dish.name}">&times;</button>
      </article>`).join('') : `<div class="custom-menu-empty"><strong>Your menu is empty.</strong><span>Add your first dish above to begin.</span></div>`;
    persist();
  }

  photoInput.addEventListener('change', () => {
    const file = photoInput.files?.[0];
    if (!file) return;
    if (file.size > 5 * 1024 * 1024) { notify('Please choose an image smaller than 5MB.'); photoInput.value = ''; return; }
    const reader = new FileReader();
    reader.onload = () => { selectedImage = reader.result; preview.src = selectedImage; preview.hidden = false; placeholder.hidden = true; };
    reader.readAsDataURL(file);
  });

  form.addEventListener('submit', event => {
    event.preventDefault();
    const name = document.getElementById('builder-dish-name').value.trim();
    const category = document.getElementById('builder-category').value.trim();
    const price = Number(document.getElementById('builder-dish-price').value);
    const serving = document.getElementById('builder-serving').value.trim();
    const isVeg = document.getElementById('builder-diet').value === 'veg';
    if (!name || !category || !serving || !price) return;
    const item = createMenuItem({ name, category, price, isVegetarian: isVeg, imageUrl: selectedImage || FALLBACK_DEFAULT_IMAGE, imageSource: selectedImage ? 'restaurant' : 'default' }, restaurantId);
    selectedDishes.set(item.id, { ...item, img: item.imageUrl, isVeg, serving });
    form.reset(); selectedImage = null; preview.hidden = true; preview.src = ''; placeholder.hidden = false;
    activeCategory = category; render(); notify(`${name} added to ${category}.`);
  });

  tabs.addEventListener('click', event => { const button = event.target.closest('[data-category]'); if (!button) return; activeCategory = button.dataset.category; render(); });
  list.addEventListener('click', event => { const button = event.target.closest('.remove-custom-dish'); if (!button) return; selectedDishes.delete(button.dataset.id); if (activeCategory !== 'All' && ![...selectedDishes.values()].some(d => d.category === activeCategory)) activeCategory = 'All'; render(); notify('Dish removed from your menu.'); });
  next.addEventListener('click', event => { if (!selectedDishes.size) { event.preventDefault(); notify('Add at least one dish before previewing your menu.'); } else persist(); });
  render();
  if (upgradedDemoImages) persist();
});
