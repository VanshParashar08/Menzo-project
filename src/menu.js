import { loadRestaurantData } from './data/defaultMenu.js';
import { getEvaluationDemoMenu } from './data/evaluationDemoMenu.js';
import { renderCustomerMenu } from './components/renderCustomerMenu.js';
import { getRestaurantMenuItems, loadPublishedRestaurantMenu } from './services/dishLibraryService.js';
import { resolveTableParam } from './services/tableService.js';

document.addEventListener('DOMContentLoaded', async () => {
  const mount = document.getElementById('customer-menu-mount');
  if (!mount) return;

  // 1. Load base restaurant data
  const restaurant = loadRestaurantData();

  // 2. Check URL params or localStorage overrides
  const urlParams = new URLSearchParams(window.location.search);
  const paramRestName = urlParams.get('restaurant');
  const savedRestName = localStorage.getItem('menzo_restaurant_name');
  if (paramRestName) {
    restaurant.name = paramRestName;
  } else if (savedRestName) {
    restaurant.name = savedRestName;
  } else {
    restaurant.name = "Rohan's Café";
  }

  // 3. Resolve table number from query parameter (e.g. ?t=3, ?table=T3)
  const rawTableParam = urlParams.get('t') || urlParams.get('table');
  if (rawTableParam) {
    const resolvedTable = resolveTableParam(rawTableParam);
    restaurant.tableNumber = resolvedTable ? resolvedTable.label : `Table ${rawTableParam}`;
  }

  // 4. Load the restaurant's saved menu. Never clear storage here: this is the
  // customer-facing page and it must reliably show dishes created in onboarding.
  const publishedMenuItems = await loadPublishedRestaurantMenu(restaurant.name);
  const savedMenuItems = getRestaurantMenuItems(restaurant.name);
  const fullMenuItems = publishedMenuItems.length > 0
    ? publishedMenuItems
    : (savedMenuItems.length > 0 ? savedMenuItems : getEvaluationDemoMenu(restaurant.name));

  // Group into categories (empty if no dishes added)
  const catMap = {};
  fullMenuItems.forEach(dish => {
    const catName = dish.category || "Starters";
    if (!catMap[catName]) {
      catMap[catName] = [];
    }
    catMap[catName].push({
      id: dish.id,
      name: dish.name,
      price: dish.price,
      pricingType: dish.pricingType || 'single',
      variants: dish.variants || [],
      addOns: dish.addOns || [],
      description: dish.description || '',
      imageUrl: dish.imageUrl,
      imageSource: dish.imageSource || 'default',
      isVegetarian: dish.isVegetarian !== false,
      isBestseller: Boolean(dish.isBestseller),
      badges: dish.isBestseller ? ["Bestseller"] : []
    });
  });

  restaurant.categories = Object.keys(catMap).map((catName, idx) => ({
    id: `cat-${idx}-${catName.toLowerCase().replace(/\s+/g, '-')}`,
    name: catName,
    items: catMap[catName]
  }));

  document.title = `${restaurant.name} — Contactless Menu`;

  // 5. Mount customer menu
  renderCustomerMenu(mount, restaurant);
});
