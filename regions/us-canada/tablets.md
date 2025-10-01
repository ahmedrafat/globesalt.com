---
layout: page
title: US/Canada — Tablets
permalink: /regions/us-canada/tablets/
---
**US/Canada → Tablets**
<ul>
  {% assign items = site.products | where: "category", "tablets" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "US" or p.regions contains "Canada"  ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
