---
layout: page
title: EU/UK — Industrial
permalink: /regions/eu-uk/industrial/
---
**EU/UK → Industrial**
<ul>
  {% assign items = site.products | where: "category", "industrial" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "EU" or p.regions contains "UK"  ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
