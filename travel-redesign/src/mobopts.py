T='/home/user/portfolio/travel-redesign/'
src=open(T+'portfolio-v8.html',encoding='utf-8').read()
A_CSS='''
    .brand-more { display: none; }
    @media (max-width: 560px) {
      .brand-static.is-collapsed .brand-item:nth-child(n+13) { display: none; }
      .brand-more { display: inline-flex; align-items: center; gap: 6px; margin-top: 12px; padding: 8px 14px; border: 1px solid rgba(60,42,26,0.25); border-radius: 999px; background: transparent; color: var(--ink); font: inherit; font-size: 13px; font-weight: 700; cursor: pointer; }
      .brand-more::after { content: "↓"; font-size: 12px; }
      .brand-more[aria-expanded="true"]::after { content: "↑"; }
    }
'''
A_JS='''
  <script>
    (() => {
      const list = document.querySelector(".brand-static"); if (!list) return;
      const total = list.children.length;
      list.classList.add("is-collapsed");
      const btn = document.createElement("button");
      btn.type = "button"; btn.className = "brand-more"; btn.setAttribute("aria-expanded", "false");
      const label = () => btn.textContent = list.classList.contains("is-collapsed") ? `${total}곳 전체 보기` : "접기";
      label();
      btn.addEventListener("click", () => { const c = list.classList.toggle("is-collapsed"); btn.setAttribute("aria-expanded", String(!c)); label(); });
      list.after(btn);
    })();
  </script>
'''
B_CSS='''
    .brand-swipe-hint { display: none; }
    @media (max-width: 560px) {
      .partner-list { position: relative; }
      .brand-static { display: grid; grid-auto-flow: column; grid-template-rows: repeat(3, auto); grid-auto-columns: max-content; justify-content: start; justify-items: start; gap: 6px 6px; overflow-x: auto; margin-right: calc(var(--gutter) * -1); padding-right: var(--gutter); scroll-snap-type: x proximity; scrollbar-width: none; -webkit-mask: linear-gradient(90deg, #000 85%, transparent); mask: linear-gradient(90deg, #000 85%, transparent); }
      .brand-static::-webkit-scrollbar { display: none; }
      .brand-static .brand-item { scroll-snap-align: start; white-space: nowrap; }
      .brand-swipe-hint { display: block; margin-top: 10px; color: var(--muted); font-size: 12px; font-weight: 600; }
    }
'''
B_HTML='<p class="brand-swipe-hint" aria-hidden="true">옆으로 넘겨서 45곳 모두 보기 →</p>'
import re
for k,css,js,html in (('A',A_CSS,A_JS,''),('B',B_CSS,'',B_HTML)):
    o=src.replace('</head>','  <style>'+css+'  </style>\n</head>',1)
    if js: o=o.replace('</body>',js+'</body>',1)
    if html:
        m=re.search(r'(<div class="brand-cloud brand-static">.*?\n\s*</div>)',o,re.S); o=o[:m.end()]+'\n          '+html+o[m.end():]
    open(T+f'brands-mobile-{k}.html','w',encoding='utf-8').write(o); print(k)
