/* Single source of truth for prices on the website.
   apps-script/Code.gs has the same numbers and re-checks every order, so keep them in sync. */
window.BB_PRICING = {
  bag: 35,               // per bag, wash + dry + fold or hang
  minBags: 2,            // minimum per pickup
  deliveryFee: 10,
  freeDeliveryOver: 100, // order total before delivery, strictly over
  ironPerGarment: 3,
  taxRate: 0
};
window.BB_PRICING.quote = function (o) {
  var P = window.BB_PRICING;
  var bags = Math.max(P.minBags, parseInt(o.bags, 10) || P.minBags);
  var iron = Math.max(0, parseInt(o.iron, 10) || 0);
  var bagsTotal = bags * P.bag;
  var ironTotal = iron * P.ironPerGarment;
  var subtotal = bagsTotal + ironTotal;
  var delivery = subtotal > P.freeDeliveryOver ? 0 : P.deliveryFee;
  var tax = Math.round((subtotal + delivery) * P.taxRate * 100) / 100;
  return { bags: bags, iron: iron, bagsTotal: bagsTotal, ironTotal: ironTotal, subtotal: subtotal,
           delivery: delivery, freeDelivery: delivery === 0, tax: tax, total: subtotal + delivery + tax };
};
window.BB_PRICING.money = function (n) {
  return "$" + (Math.round(n * 100) / 100).toFixed(n % 1 ? 2 : 0);
};
