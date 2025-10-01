---
layout: page
title: US/Canada — Vacuum
permalink: /regions/us-canada/vacuum/
---
**US/Canada → Vacuum**
<ul>
  {% assign items = site.products | where: "category", "vacuum" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "US" or p.regions contains "Canada"  ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
