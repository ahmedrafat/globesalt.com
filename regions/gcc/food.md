---
layout: page
title: GCC/MENA — Food
permalink: /regions/gcc/food/
---
**GCC/MENA → Food**
<ul>
  {% assign items = site.products | where: "category", "food" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "GCC" or p.regions contains "GCC" or p.regions contains "MENA" ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
