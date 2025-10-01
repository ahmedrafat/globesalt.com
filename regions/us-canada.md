---
layout: page
title: US/Canada
permalink: /regions/us-canada/
---
**US/Canada-focused products**
<ul>
  {% assign na = site.products | where_exp: "p","p.regions contains 'US' or p.regions contains 'Canada'" %}
  {% for p in na %}
    <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
  {% endfor %}
</ul>
