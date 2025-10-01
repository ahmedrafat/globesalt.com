---
layout: page
title: Products
permalink: /products/
---
<ul>
{% assign sorted = site.products | sort: 'title' %}
{% for p in sorted %}
  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a> — {{ p.category }}</li>
{% endfor %}
</ul>


> Tip: Each product page includes downloads. Auto-generated TDS will appear in `/downloads/tds/*.pdf` after CI builds.


{% include category-nav.html %}
