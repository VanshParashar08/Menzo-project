// Offline-safe menu used only for the prepared evaluation restaurant. It keeps
// the QR experience demonstrable even if Firestore is unavailable on the venue Wi-Fi.
const TEST_RESTAURANT = "Test Owner's Restaurant";

const evaluationItems = [
  { name: 'Masala Dosa', category: 'Breakfast', price: 140, imageUrl: '/images/dishes/masala_dosa.jpg', isVegetarian: true },
  { name: 'Paneer Tikka', category: 'Starters', price: 260, imageUrl: '/images/dishes/paneer_tikka.jpg', isVegetarian: true },
  { name: 'Butter Chicken', category: 'Main Course', price: 320, imageUrl: '/images/dishes/butter_chicken.jpg', isVegetarian: false },
  { name: 'Gulab Jamun', category: 'Desserts', price: 100, imageUrl: '/images/dishes/gulab_jamun.jpg', isVegetarian: true },
  { name: 'Mango Lassi', category: 'Beverages', price: 120, imageUrl: '/images/dishes/nimbu_pani.jpg', isVegetarian: true }
];

export function getEvaluationDemoMenu(restaurantName) {
  if (restaurantName !== TEST_RESTAURANT) return [];
  return evaluationItems.map((item, index) => ({
    id: `evaluation_${index + 1}`,
    description: 'Prepared fresh with traditional spices.',
    pricingType: 'single',
    variants: [],
    addOns: [],
    imageSource: 'stock',
    ...item
  }));
}
