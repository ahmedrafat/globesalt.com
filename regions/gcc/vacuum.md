---
layout: page
title: GCC/MENA — Vacuum
permalink: /regions/gcc/vacuum/
---
**GCC/MENA → Vacuum**
<ul>
  {% assign items = site.products | where: "category", "vacuum" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "GCC" or p.regions contains "GCC" or p.regions contains "MENA" ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
