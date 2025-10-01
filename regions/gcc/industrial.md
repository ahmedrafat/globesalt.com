---
layout: page
title: GCC/MENA — Industrial
permalink: /regions/gcc/industrial/
---
**GCC/MENA → Industrial**
<ul>
  {% assign items = site.products | where: "category", "industrial" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "GCC" or p.regions contains "GCC" or p.regions contains "MENA" ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
