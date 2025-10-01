---
layout: page
title: US/Canada — De-icing
permalink: /regions/us-canada/de-icing/
---
**US/Canada → De-icing**
<ul>
  {% assign items = site.products | where: "category", "de-icing" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "US" or p.regions contains "Canada"  ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
