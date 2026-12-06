import re, sys, importlib.util
S='/tmp/claude-0/s/568339815510/scratchpad/'
R='/home/user/portfolio/'
spec=importlib.util.spec_from_file_location('v7',S+'build_v7.py')
src7=open(S+'build_v7.py',encoding='utf-8').read().split("FILES=")[0]
ns={}; exec(src7, ns)
ns['css'] += open(S+'v8.css',encoding='utf-8').read()

NEW=[  # (ko, en, ja, zh, 이니셜)
 ('순천시','Suncheon City','順天市','顺天市','S'),
 ('홍콩관광청','Hong Kong Tourism Board','香港政府観光局','香港旅游发展局','H'),
 ('후쿠오카 타워','Fukuoka Tower','福岡タワー','福冈塔','F'),
 ('KITTE 하카타','KITTE Hakata','KITTE博多','KITTE博多','K'),
 ('캐널시티 하카타','Canal City Hakata','キャナルシティ博多','博多运河城','C'),
 ('로토제약','Rohto Pharmaceutical','ロート製薬','乐敦制药','R'),
 ('루루룬','LuLuLun','ルルルン','LuLuLun','L'),
 ('제리아신약','Zeria Pharmaceutical','ゼリア新薬','ZERIA新药','Z'),
 ('브랜든','BRANDEN','BRANDEN','BRANDEN','B'),
 ('JT 브리더','JT BREATHER','JT BREATHER','JT BREATHER','B'),
 ('KT M모바일','KT M Mobile','KT Mモバイル','KT M Mobile','M'),
]
LI={'ko':0,'en':1,'ja':2,'zh-Hans':3}
SUB={
 'ko':('SUB CHANNEL','나나와 대로','신혼부부의 일상과 커플 밈을 담는 부계정입니다. 본계정과 공동 작업으로 함께 올리기도 하며, 최고 조회수를 기록한 「남편이 짜증나게 할 때」도 두 계정이 함께 만든 콘텐츠입니다.','부계정 보기'),
 'en':('SUB CHANNEL','Nana &amp; Daero','Our second account for newlywed daily life and couple memes. We sometimes co-post with the main account. Our most-viewed reel, “When My Husband Annoys Me,” was made together by both accounts.','View Sub Account'),
 'ja':('SUB CHANNEL','ナナとデロ','新婚夫婦の日常とカップルミームを発信するサブアカウントです。本アカウントと共同投稿することもあり、最高再生数を記録した「夫にイライラするとき」も2つのアカウントで一緒に制作したコンテンツです。','サブアカウントを見る'),
 'zh-Hans':('SUB CHANNEL','Nana &amp; Daero','记录新婚日常与情侣搞笑内容的副账号。有时会与主账号联合发布，播放量最高的《当老公惹我烦的时候》也是两个账号共同制作的内容。','查看副账号'),
}
FIX={
 'ko':[
  (r'참고 자료의 핵심은 조회수 자체보다 조회 이후의 행동입니다\.\s*대로와 나나의 협업 콘텐츠도 릴스 도달, 저장과 공유, 블로그 상세 탐색,\s*브랜드 상세 탐색으로 이어지는 구조를 제안할 수 있습니다\.',
   '협업 콘텐츠의 핵심은 조회수 자체보다 조회 이후의 행동입니다.\n            대로와 나나는 릴스 도달에서 저장과 공유, 블로그 상세 탐색,\n            브랜드 페이지 방문까지 이어지는 흐름으로 설계합니다.'),
  (r'부계정 콜라보레이션 콘텐츠로 높은 공유량과 대중적인 확산력이 확인된 여행 숏폼 사례입니다\.',
   '부계정 &#39;나나와 대로&#39;와 공동 작업으로 올린 커플 숏폼으로, 높은 공유량과 대중적인 확산력이 확인된 사례입니다.'),
  (r'대로와 나나의 여행 정보는 단순 조회에서 끝나지 않고, 저장과 일정 참고, 자료 전송으로\s*팔로워의 감사 메시지로 이어집니다\.',
   '대로와 나나의 여행 정보는 단순 조회에서 끝나지 않습니다.\n            저장해 두고 일정에 참고하고 자료를 받아 가며, 팔로워의 감사 메시지로 이어집니다.'),
 ],
 'en':[(r'A secondary-account collaboration content case that showed high shareability and broad public reach\.',
        'A couple short-form video co-posted with our secondary account, Nana &amp; Daero, showing high shareability and broad public reach.')],
 'ja':[(r'サブアカウントとのコラボレーションコンテンツとして、高い共有数と大衆的な拡散力が確認された旅行ショート動画の事例です。',
        'サブアカウント「ナナとデロ」との共同投稿による夫婦ショート動画で、高い共有数と大衆的な拡散力が確認された事例です。')],
 'zh-Hans':[(r'与副账号联合创作的旅行短视频，展现了高分享量和广泛的大众传播力。',
        '与副账号 Nana &amp; Daero 联合发布的夫妻短视频，展现了高分享量和广泛的大众传播力。')],
}
AI_URL='https://daeronana.com/portfolio-ai/'
AIL={'ko':'AI 포트폴리오','en':'AI Portfolio','ja':'AIポートフォリオ','zh-Hans':'AI 作品集'}
SIZE=['삼성전자', 'Visa', '카카오페이', '유니온페이', '홍콩관광청', '돈키호테', 'PPIH', '에어비앤비', '스카이스캐너', '나리타공항', '서울특별시', 'JCB', 'DJI', 'Aeon', '샤오미', '중국남방항공', 'SK텔레콤', '캐세이퍼시픽', '트립닷컴', '일본 패밀리마트', 'GU', '유니버셜 스튜디오 재팬', '유키지루시 메그밀크', '세이부 철도', '로토제약', 'KT M모바일', '하나투어', 'Insta360', '클룩', '티웨이(트리니티항공)', '피치항공', '마이리얼트립', 'KITTE 하카타', '캐널시티 하카타', '제리아신약', 'Grapestone (도쿄 바나나)', '후쿠오카 타워', '본도시락', '한솥', '루루룬', '카메노이 호텔', '순천시', '도쿠시마 관광청', '브랜든', 'JT 브리더']
TOP_N=13
def extra(o, lang):
    o,n=re.subn(r'(<a class="nav-link" href="#contact">[^<]*</a>)',lambda m: m.group(1)+f'\n          <a class="nav-ai" href="{AI_URL}" target="_blank" rel="noreferrer" aria-label="{AIL[lang]}"><span class="nav-ai-full">{AIL[lang]}</span><span class="nav-ai-short" aria-hidden="true">AI</span></a>',o); assert n==1
    logos=ns['logos']; i=LI[lang]
    items=[]
    for row in NEW:
        name=row[i]; ko=row[0]
        if ko in logos: items.append(f'<div class="brand-item"><img src="assets/brand-logos/{logos[ko]}" alt="" loading="lazy"><span>{name}</span></div>')
        else: items.append(f'<div class="brand-item"><span class="brand-initial" aria-hidden="true">{row[4]}</span><span>{name}</span></div>')
    m=re.search(r'(<div class="brand-cloud"[^>]*>.*?)(\n\s*</div>\s*</div>)',o,re.S); assert m
    o=o[:m.end(1)]+''.join('\n            '+x for x in items)+o[m.end(1):]
    lab,name,desc,btn=SUB[lang]
    block=(f'\n        <div class="sub-channel">\n          <div>\n            <p class="sub-channel-label">{lab}</p>\n'
           f'            <h3>{name}<span>@nana._.daero</span></h3>\n            <p>{desc}</p>\n          </div>\n'
           f'          <a class="button secondary" href="https://www.instagram.com/nana._.daero/" target="_blank" rel="noreferrer">{btn}</a>\n        </div>')
    m=re.search(r'(<section id="about".*?<div class="intro-grid">.*?</div>\n)(\s*</section>)',o,re.S); assert m
    o=o[:m.end(1)].rstrip('\n')+block+'\n'+o[m.start(2):]
    if lang in ('en','zh-Hans'):
        o,n=re.subn(r'<h1 id="hero-title">',r'<h1 id="hero-title" class="hero-name-latin">',o); assert n==1
    # 브랜드: 움직임 없이 전부 보이게, 회사 규모가 큰 순서로
    import csv
    KO=[r['브랜드'] for r in csv.DictReader(open(R+'assets/brand-logos/index.tsv',encoding='utf-8'),delimiter='\t')]
    m=re.search(r'<div class="brand-cloud">(.*?)(\n\s*</div>\n\s*</div>)',o,re.S); assert m
    its=re.findall(r'<div class="brand-item">.*?</span></div>',m.group(1)); assert len(its)==len(KO)==len(SIZE)
    assert sorted(SIZE)==sorted(KO)
    body=''.join('\n            '+its[KO.index(n)] for n in SIZE)
    o=o[:m.start()]+'<div class="brand-cloud brand-static">'+body+m.group(2)+o[m.end():]
    MORE={'ko':('{n}곳 전체 보기','접기'),'en':('See all {n}','Show less'),'ja':('全{n}社を見る','閉じる'),'zh-Hans':('查看全部 {n} 个','收起')}[lang]
    js=('\n  <script>\n    (() => {\n      const list = document.querySelector(".brand-static"); if (!list) return;\n'
        '      const n = list.children.length, more = "'+MORE[0]+'".replace("{n}", n), less = "'+MORE[1]+'";\n'
        '      list.classList.add("is-collapsed");\n'
        '      const btn = document.createElement("button");\n'
        '      btn.type = "button"; btn.className = "brand-more"; btn.setAttribute("aria-expanded", "false"); btn.textContent = more;\n'
        '      btn.addEventListener("click", () => { const c = list.classList.toggle("is-collapsed"); btn.setAttribute("aria-expanded", String(!c)); btn.textContent = c ? more : less; });\n'
        '      list.after(btn);\n    })();\n  </script>\n')
    assert o.count('</body>')==1
    o=o.replace('</body>',js+'</body>')
    for pat,rep in FIX[lang]:
        o,n=re.subn(pat,rep,o); assert n==1,(lang,pat[:30])
    return o
# build()를 감싸서 extra 적용
orig_open=open
def build(f,out,prefix=''):
    tmp=out+'.tmp'
    ns['build'](f,tmp,prefix)
    o=orig_open(tmp,encoding='utf-8').read()
    import os; os.remove(tmp)
    lang=re.search(r'<html lang="([^"]*)"',o).group(1)
    o=extra(o,lang)
    if prefix: o=o.replace('src="assets/brand-logos/','src="'+prefix+'assets/brand-logos/') if 'src="'+prefix+'assets/brand-logos' not in o.split('sub-channel')[0][-1:] else o
    orig_open(out,'w',encoding='utf-8').write(o); print(out,lang)
FILES=['index.html']+[f'daeronana_portfolio_{l}_media_kit_v7.html' for l in ('ko','en','jp','zh')]
if sys.argv[1:]==['root']:
    for f in FILES: build(f,R+f)
else:
    build('index.html',R+'travel-redesign/portfolio-v8.html','../')
    for l in ('en','jp','zh'): build(f'daeronana_portfolio_{l}_media_kit_v7.html',R+f'travel-redesign/portfolio-v8-{l}.html','../')
