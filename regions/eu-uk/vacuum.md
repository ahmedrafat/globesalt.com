---
layout: page
title: EU/UK — Vacuum
permalink: /regions/eu-uk/vacuum/
---
**EU/UK → Vacuum**
<ul>
  {% assign items = site.products | where: "category", "vacuum" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "EU" or p.regions contains "UK"  ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
