---
layout: page
title: News
permalink: /news/
redirect_from: /blog/
---
<ul>
  {% for post in site.posts %}
  <li><a href="{{ post.url | relative_url }}">{{ post.title }}</a>
    <span class="post-meta">— {{ post.date | date: "%b %d, %Y" }}</span></li>
  {% endfor %}
</ul>
