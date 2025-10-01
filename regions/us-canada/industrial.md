---
layout: page
title: US/Canada — Industrial
permalink: /regions/us-canada/industrial/
---
**US/Canada → Industrial**
<ul>
  {% assign items = site.products | where: "category", "industrial" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "US" or p.regions contains "Canada"  ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
