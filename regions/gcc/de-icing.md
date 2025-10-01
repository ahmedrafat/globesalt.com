---
layout: page
title: GCC/MENA — De-icing
permalink: /regions/gcc/de-icing/
---
**GCC/MENA → De-icing**
<ul>
  {% assign items = site.products | where: "category", "de-icing" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "GCC" or p.regions contains "GCC" or p.regions contains "MENA" ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
