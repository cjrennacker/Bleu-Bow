/* 20 mile circle around Verrado (Leaflet + OpenStreetMap tiles) */
(function () {
  var el = document.getElementById("map");
  if (!el || !window.L) return;
  var c = [33.4867, -112.5104];                       // Verrado (approximate center)
  var miles = 20, meters = miles * 1609.344;
  var map = L.map(el, { scrollWheelZoom: false, dragging: !L.Browser.mobile, tap: false, zoomControl: true });
  map.setView(c, 9);
  var tiles = L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 17, referrerPolicy: "strict-origin-when-cross-origin", attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }).addTo(map);
  var warned = false;
  tiles.on("tileerror", function () {
    if (warned) return; warned = true;
    var n = document.createElement("p"); n.className = "note"; n.style.margin = "8px 0 0";
    n.textContent = "The base map could not load here. It loads once the site is live. The circle still shows 20 miles around Verrado.";
    el.parentNode.parentNode.appendChild(n);
  });
  var circle = L.circle(c, { radius: meters, color: "#313988", weight: 3, fillColor: "#313988", fillOpacity: 0.12 }).addTo(map);
  L.marker(c, { icon: L.divIcon({ className: "", html: '<div class="map-pin"><img src="assets/img/icon-pin.svg" alt=""></div>', iconSize: [40, 40], iconAnchor: [20, 40] }), keyboard: false })
    .addTo(map).bindTooltip("Verrado", { direction: "right", offset: [14, -18] });
  map.invalidateSize();
  map.fitBounds(circle.getBounds(), { padding: [10, 10] });
  window.addEventListener("resize", function () { map.invalidateSize(); map.fitBounds(circle.getBounds(), { padding: [10, 10] }); });
})();
