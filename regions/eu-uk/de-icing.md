---
layout: page
title: EU/UK — De-icing
permalink: /regions/eu-uk/de-icing/
---
**EU/UK → De-icing**
<ul>
  {% assign items = site.products | where: "category", "de-icing" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "EU" or p.regions contains "UK"  ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
