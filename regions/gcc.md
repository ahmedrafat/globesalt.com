---
layout: page
title: GCC/MENA
permalink: /regions/gcc/
---
**GCC/MENA-focused products**
<ul>
  {% assign gcc = site.products | where_exp: "p","p.regions contains 'GCC' or p.regions contains 'MENA'" %}
  {% for p in gcc %}
    <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
  {% endfor %}
</ul>
