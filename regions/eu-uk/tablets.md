---
layout: page
title: EU/UK — Tablets
permalink: /regions/eu-uk/tablets/
---
**EU/UK → Tablets**
<ul>
  {% assign items = site.products | where: "category", "tablets" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "EU" or p.regions contains "UK"  ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
