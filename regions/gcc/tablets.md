---
layout: page
title: GCC/MENA — Tablets
permalink: /regions/gcc/tablets/
---
**GCC/MENA → Tablets**
<ul>
  {% assign items = site.products | where: "category", "tablets" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "GCC" or p.regions contains "GCC" or p.regions contains "MENA" ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
