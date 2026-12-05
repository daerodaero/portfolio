import re, csv, subprocess, sys
S='/tmp/claude-0/s/568339815510/scratchpad/'
R='/home/user/portfolio/'
BASE='411e6eb'
css=''.join(open(S+n,encoding='utf-8').read() for n in ('v4.css','motion.css','v6-cards.css','lang.css','v7.css'))
head_js='  <script>if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) document.documentElement.classList.add("js");</script>\n'
js=open(S+'motion-v7.js',encoding='utf-8').read()
logos={r['브랜드']:r['파일'] for r in csv.DictReader(open(R+'assets/brand-logos/index.tsv',encoding='utf-8'),delimiter='\t')}
git=lambda f: subprocess.run(['git','-C',R,'show',f'{BASE}:{f}'],capture_output=True,text=True).stdout
order=[logos[n] for n in re.findall(r'<div class="brand-item"><img[^>]*><span>([^<]*)</span>',git('index.html'))]
UI={'ko':('복사','복사됐어요','메일 앱으로 보내기','이메일 주소 복사'),
    'en':('Copy','Copied','Open in mail app','Copy email address'),
    'ja':('コピー','コピーしました','メールアプリで開く','メールアドレスをコピー'),
    'zh-Hans':('复制','已复制','用邮件应用打开','复制邮箱地址')}
def build(f, out, prefix=''):
    o=git(f)
    lang=re.search(r'<html lang="([^"]*)"',o).group(1)
    a=o.index('  <style>'); b=o.index('</style>',a)+len('</style>\n')
    o=o[:a]+css+head_js+o[b:]
    s=o.index('  <script>\n    const reactionCarousel'); e=o.index('</script>',s)+len('</script>\n')
    o=o[:s]+js+o[e:]
    it=iter(order)
    o,n=re.subn(r'(<div class="brand-item"><img(?: class="logo-wide")?) src="[^"]*"',lambda m: f'{m.group(1)} src="assets/brand-logos/{next(it)}"',o); assert n==34
    assert o.count('<strong>118,000+</strong>')==2; o=o.replace('<strong>118,000+</strong>','<strong>120,000+</strong>')
    o,n=re.subn(r'(<div class="button-row">\s*<a class="button primary" href=")mailto:dleogh888@naver\.com"',r'\1#contact"',o,count=1); assert n==1
    t,d,m,al=UI[lang]
    new=(f'<div class="contact-actions">\n            <button class="button copy-email" type="button" data-copy="dleogh888@naver.com" data-done="{d}" aria-label="{al}">'
         f'<span class="copy-text">dleogh888@naver.com</span><span class="copy-tag">{t}</span></button>\n'
         f'            <a class="contact-mail" href="mailto:dleogh888@naver.com">{m}</a>\n          </div>')
    o,n=re.subn(r'<a class="button" href="mailto:dleogh888@naver\.com">dleogh888@naver\.com</a>',new,o); assert n==1,n
    css_url_fix='url("assets/' if not prefix else 'url("../assets/'
    o=o.replace('url("../assets/',css_url_fix)
    if prefix: o=o.replace('src="assets/','src="'+prefix+'assets/').replace('url("assets/','url("'+prefix+'assets/')
    open(out,'w',encoding='utf-8').write(o); print(out,lang)
FILES=['index.html']+[f'daeronana_portfolio_{l}_media_kit_v7.html' for l in ('ko','en','jp','zh')]
if sys.argv[1:]==['root']:
    for f in FILES: build(f, R+f)
else:
    build('index.html', R+'travel-redesign/portfolio-v7.html', '../')
    for l in ('en','jp','zh'): build(f'daeronana_portfolio_{l}_media_kit_v7.html', R+f'travel-redesign/portfolio-v7-{l}.html', '../')
