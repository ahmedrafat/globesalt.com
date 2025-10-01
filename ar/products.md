---
layout: page
title: المنتجات
permalink: /ar/products/
lang: ar
---
<ul>
  {% assign items = site.pages | where_exp: "p","p.path contains 'ar/_products/'" %}
  {% for p in items %}
    <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a></li>
  {% endfor %}
</ul>
