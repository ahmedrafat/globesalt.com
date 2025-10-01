---
layout: page
title: EU/UK
permalink: /regions/eu-uk/
---
**EU/UK-focused products**
<ul>
  {% assign eu = site.products | where_exp: "p","p.regions contains 'EU' or p.regions contains 'UK'" %}
  {% for p in eu %}
    <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
  {% endfor %}
</ul>
