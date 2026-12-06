import re
T='/home/user/portfolio/travel-redesign/'
src=open(T+'portfolio-v8.html',encoding='utf-8').read()
m=re.search(r'(<div class="brand-cloud">)(.*?)(\n\s*</div>\n\s*</div>)',src,re.S)
items=re.findall(r'<div class="brand-item">(.*?)</div>',m.group(2))
B={}
for it in items:
    name=re.search(r'<span>([^<]*)</span>$',it).group(1); img=re.search(r'<img[^>]*>',it).group(0)
    B[name]=img
CATS=[('관광청·지자체',['서울특별시','순천시','도쿠시마 관광청','홍콩관광청']),
 ('항공·공항·철도',['캐세이퍼시픽','중국남방항공','피치항공','티웨이(트리니티항공)','나리타공항','세이부 철도']),
 ('여행 플랫폼',['하나투어','마이리얼트립','클룩','트립닷컴','스카이스캐너','에어비앤비']),
 ('결제·통신',['Visa','JCB','유니온페이','카카오페이','SK텔레콤','KT M모바일']),
 ('디바이스',['삼성전자','DJI','Insta360','샤오미']),
 ('쇼핑·명소·숙박',['유니버셜 스튜디오 재팬','돈키호테','PPIH','Aeon','GU','일본 패밀리마트','후쿠오카 타워','KITTE 하카타','캐널시티 하카타','카메노이 호텔']),
 ('뷰티·제약·푸드·라이프',['로토제약','제리아신약','루루룬','유키지루시 메그밀크','Grapestone (도쿄 바나나)','본도시락','한솥','브랜든','JT 브리더'])]
used=[n for _,ns in CATS for n in ns]
assert sorted(used)==sorted(B), (set(B)-set(used), set(used)-set(B))
def chip(n): return f'<div class="brand-item">{B[n]}<span>{n}</span></div>'
def optA():
    g=''.join(f'\n            <div class="brand-group"><p class="brand-group-title">{c}<span>{len(ns)}</span></p><div class="brand-group-items">'+''.join(chip(n) for n in ns)+'</div></div>' for c,ns in CATS)
    return f'<div class="brand-groups">{g}\n          </div>'
def optB():
    t=''.join(f'\n            <div class="brand-tile">{B[n]}<span>{n}</span></div>' for _,ns in CATS for n in ns)
    return f'<div class="brand-wall">{t}\n          </div>'
def optC():
    r=''
    for c,ns in CATS:
        r+=f'\n            <div class="brand-row"><p class="brand-row-title">{c}<span>{len(ns)}</span></p><ul class="brand-row-items">'+''.join(f'<li>{B[n]}<span>{n}</span></li>' for n in ns)+'</ul></div>'
    return f'<div class="brand-table">{r}\n          </div>'
CSS={
'A':'''
    .partner-list-title span.count, .brand-total { color: var(--terra); }
    .brand-groups { columns: 2; column-gap: 40px; }
    .brand-group { break-inside: avoid; margin-bottom: 26px; }
    .brand-group-title { display: flex; align-items: baseline; gap: 6px; margin-bottom: 10px; font-size: 13px; font-weight: 800; letter-spacing: -0.01em; }
    .brand-group-title span { color: var(--terra); font-size: 12px; font-weight: 700; }
    .brand-group-items { display: flex; flex-wrap: wrap; gap: 8px; }
    @media (max-width: 760px) { .brand-groups { columns: 1; } .brand-group { margin-bottom: 20px; } }
''',
'B':'''
    .brand-wall { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px; }
    .brand-tile { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px; min-height: 104px; padding: 16px 10px; border-radius: 16px; background: rgba(255,255,255,0.62); text-align: center; font-size: 13px; font-weight: 700; line-height: 1.35; letter-spacing: -0.02em; transition: background 200ms ease, transform 200ms ease; }
    .brand-tile:hover { background: #fff; transform: translateY(-2px); }
    .brand-tile img { width: 34px; height: 34px; object-fit: contain; border-radius: 8px; }
    .brand-tile img.logo-wide { width: 64px; border-radius: 0; }
    @media (max-width: 560px) { .brand-wall { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px; } .brand-tile { min-height: 88px; padding: 12px 6px; gap: 8px; font-size: 11.5px; border-radius: 12px; } .brand-tile img { width: 28px; height: 28px; } .brand-tile img.logo-wide { width: 52px; } }
''',
'C':'''
    .brand-table { border-bottom: 1px solid rgba(60,42,26,0.18); }
    .brand-row { display: grid; grid-template-columns: 200px minmax(0, 1fr); gap: 24px; padding: 18px 0; border-top: 1px solid rgba(60,42,26,0.18); }
    .brand-row:first-child { border-top: 2px solid var(--ink); }
    .brand-row-title { display: flex; align-items: baseline; gap: 6px; font-size: 14px; font-weight: 800; letter-spacing: -0.01em; }
    .brand-row-title span { color: var(--terra); font-size: 12px; font-weight: 700; }
    .brand-row-items { display: flex; flex-wrap: wrap; gap: 10px 22px; margin: 0; padding: 0; list-style: none; }
    .brand-row-items li { display: inline-flex; align-items: center; gap: 8px; font-size: 14px; font-weight: 600; letter-spacing: -0.02em; }
    .brand-row-items img { width: 20px; height: 20px; object-fit: contain; border-radius: 5px; }
    .brand-row-items img.logo-wide { width: 36px; border-radius: 0; }
    @media (max-width: 560px) { .brand-row { grid-template-columns: 1fr; gap: 10px; padding: 14px 0; } .brand-row-items { gap: 8px 16px; } .brand-row-items li { font-size: 13px; } }
'''}
for k,f in (('A',optA),('B',optB),('C',optC)):
    o=src[:m.start()]+f()+m.group(3)+src[m.end():]
    o=o.replace('<p class="partner-list-title">주요 협업 브랜드</p>','<p class="partner-list-title">주요 협업 브랜드 <span class="brand-total">45</span></p>',1)
    o=o.replace('</head>','  <style>'+CSS[k]+'    .brand-total { margin-left: 4px; color: var(--terra); }\n  </style>\n</head>',1)
    open(T+f'brands-option-{k}.html','w',encoding='utf-8').write(o); print(k, o.count('brand-cloud"'))
