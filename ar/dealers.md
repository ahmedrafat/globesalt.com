---
layout: page
title: الوكلاء والشركاء
permalink: /ar/dealers/
lang: ar
---
<div id="map" style="height: 420px; border-radius: 12px; margin-bottom: 14px;"></div>
<ul id="dealer-list"></ul>

<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin=""/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>
<script>
const data = {{ site.data.dealers | jsonify }};
const map = L.map('map', { attributionControl: false }).setView([30.0444, 31.2357], 2);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 18 }).addTo(map);

const list = document.getElementById('dealer-list');
data.forEach(d => {
  const m = L.marker([d.lat, d.lng]).addTo(map);
  m.bindPopup(`<b>${d.name}</b><br>${d.address}<br><a href="mailto:${d.email}">${d.email}</a><br>${d.phone}`);
  const li = document.createElement('li');
  li.innerHTML = `<strong>${d.name}</strong> — ${d.address} — <a href="mailto:${d.email}">${d.email}</a> — ${d.phone}`;
  list.appendChild(li);
});
</script>
