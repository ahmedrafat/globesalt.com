---
layout: page
title: GCC/MENA — Feed
permalink: /regions/gcc/feed/
---
**GCC/MENA → Feed**
<ul>
  {% assign items = site.products | where: "category", "feed" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "GCC" or p.regions contains "GCC" or p.regions contains "MENA" ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
