---
layout: page
title: Search Products
permalink: /search/
---
<input id="q" type="search" placeholder="Search by title, category, purity, size, region…" style="width:100%;padding:10px;border-radius:8px;border:1px solid rgba(255,255,255,.15);background:#0f141a;color:#fff;margin-bottom:12px">
<div id="results"></div>

<script>
async function loadIndex(){
  const r = await fetch('{{ "/assets/search.json" | relative_url }}');
  return r.json();
}
function score(item, q){
  q = q.toLowerCase();
  const hay = [item.title, item.category, item.purity, item.moisture, item.size, item.packaging, (item.regions||[]).join(" ")].join(" ").toLowerCase();
  let s = 0;
  q.split(/\s+/).forEach(tok => { if (hay.includes(tok)) s += 1; });
  return s;
}
function render(items){
  const box = document.getElementById('results');
  if(!items.length){ box.innerHTML = "<p>No results.</p>"; return; }
  box.innerHTML = "<ul>" + items.map(i=>`<li><a href="${i.url}">${i.title}</a> — ${i.category||''}</li>`).join("") + "</ul>";
}
let idx = [];
loadIndex().then(j=>{ idx = j; render(idx);} );

const input = document.getElementById('q');
input.addEventListener('input', function(){
  const q = this.value.trim();
  if(!q){ render(idx); return; }
  const ranked = idx.map(x=>[score(x,q), x]).filter(([s,_])=>s>0).sort((a,b)=>b[0]-a[0]).map(([_,x])=>x);
  render(ranked.slice(0,200));
});
</script>
