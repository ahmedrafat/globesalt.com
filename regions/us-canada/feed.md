---
layout: page
title: US/Canada — Feed
permalink: /regions/us-canada/feed/
---
**US/Canada → Feed**
<ul>
  {% assign items = site.products | where: "category", "feed" %}
  {% for p in items %}
    {% if p.regions and (p.regions contains "US" or p.regions contains "Canada"  ) %}
      <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
    {% endif %}
  {% endfor %}
</ul>
