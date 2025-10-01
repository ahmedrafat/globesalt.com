---
layout: page
title: US/Canada — Food
permalink: /regions/us-canada/food/
---
**US/Canada → Food**
<ul>
  {% assign items = site.products | where: "category", "food" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "US" or p.regions contains "Canada"  ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
