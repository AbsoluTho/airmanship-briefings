"""Renders decks.py to ../../annex/<deck>-NN.webp and prints the ANNEX entries for index.html (pages.json).
Usage: python3 build.py [deck ids]    (needs playwright, Chrome and Pillow)"""
import json,re,io,os,html
from playwright.sync_api import sync_playwright
from PIL import Image
import sys
from decks import D
import decks_daily,decks_misc
ONLY=set(sys.argv[1:])  # deck ids to render; none: all
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.join(HERE,'..','..')
C=dict(R='#A12638',O='#B3531D',B='#1E6FB1',P='#694BA3',G='#1E7A57',T='#0E6E79',S='#4A5B69')
CSS=''.join(f"@font-face{{font-family:'{f}';font-weight:{w};src:url('file://{ROOT}/fonts/{n}-latin-{w}-normal.woff2')}}" for f,n,ws in(('BC','barlow-condensed',(500,600,700)),('PS','ibm-plex-sans',(400,500,600)),('PM','ibm-plex-mono',(400,500))) for w in ws)+"""
*{box-sizing:border-box;margin:0}body{width:420px;height:595px;background:#fff;color:#16222D;font-family:PS;--z:1;overflow:hidden}
header{background:#102232;color:#fff;padding:22px 30px 0;height:92px}header small{display:block;font:500 13px BC;letter-spacing:.02em;text-transform:uppercase;color:#A9B7C3}
header h1{font:700 29px/1.15 BC;margin-top:4px;white-space:nowrap}
.ban{background:var(--c);color:#fff;font:700 18.5px/36px BC;padding:0 30px;height:36px;white-space:nowrap}
main{position:absolute;left:30px;right:30px;top:142px;height:402px;font-size:calc(13px*var(--z));line-height:1.36}
main.ix{top:112px;height:432px}
#in>*+*{margin-top:calc(8px*var(--z))}
h3{font:600 1em/1.2 BC;color:#5A6B79;text-transform:uppercase;letter-spacing:.01em}h3.r{color:#A12638}
#in>h3:not(:first-child){margin-top:calc(13px*var(--z))}#in>h3+*{margin-top:calc(4px*var(--z))}
b{font-weight:600}ol,ul{list-style:none;padding:0}ol{counter-reset:n}
ol li{counter-increment:n;display:flex;gap:calc(12px*var(--z))}ol li:before{content:counter(n);font:700 1.25em/1.1 BC;color:var(--c);min-width:.62em}
ol li+li{margin-top:calc(6.5px*var(--z))}ul li{padding-left:1.15em;position:relative}ul li:before{content:'';position:absolute;left:.15em;top:.53em;width:.38em;height:.38em;border-radius:50%;background:var(--c)}ul li+li{margin-top:calc(3.5px*var(--z))}
.w{background:#FAEBED;border-left:4px solid #A12638;padding:calc(7px*var(--z)) 10px;--c:#A12638}.w h3{margin-bottom:calc(3px*var(--z))}
.say{font-weight:600}img{display:block;width:100%}pre{font:500 1.05em/1.4 PM;background:#EEF2F5;border-radius:4px;padding:6px 12px}
table{border-collapse:collapse;width:100%;font-size:.95em;line-height:1.28}th{background:var(--c);color:#fff;text-align:left;font-weight:600}
th,td{border:1px solid #D0D8DE;padding:calc(4.5px*var(--z)) 7px;vertical-align:top}tr:nth-child(odd) td{background:#F3F6F8}
.q>b{display:block;font-size:1.08em}.a{display:flex;gap:10px;align-items:center;margin-top:calc(6px*var(--z));font-weight:600}.a i{flex:0 0 auto;min-width:5.6em;text-align:center;font:700 1.05em/1.75 BC;color:#fff;border-radius:3px;padding:0 .5em;white-space:nowrap}
"""+''.join(f'.a i.{k}{{background:{v}}}.a span.{k}{{color:{v}}}.t{k}{{color:{v}}}' for k,v in C.items())+"""
.ix h3{margin-top:7px!important}.ix .e{display:flex;align-items:baseline;margin-top:0!important;line-height:var(--lh)}.ix .e>b{width:24px}.ix .e>span{flex:1;white-space:nowrap}.ix .e>i{font:700 .95em BC;text-transform:uppercase}
.ix .ft{font-size:11.5px;line-height:1.35;margin-top:12px!important}
footer{position:absolute;left:30px;right:30px;bottom:14px;border-top:1px solid #C9D1D8;padding-top:4px;font-size:8.7px;line-height:1.4;color:#6A7884;display:flex;justify-content:space-between;gap:12px}
footer span:last-child{white-space:nowrap}
"""
esc=html.escape
strip=lambda h:html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h))).strip()
out=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_context(viewport=dict(width=420,height=595),device_scale_factor=1167/420).new_page()
    tmp='/tmp/_page.html'
    def shot(body,name,c):
        body=body.replace('IMGDIR','file://'+HERE+'/img');body=re.sub(r'(\d) (NM|kt|kg/h|ft|m|min|s|h|°C|%|fpm|mm|hours?)(?![A-Za-z])','\\1\u00a0\\2',body)
        open(tmp,'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body style="--c:{C[c]}">{body}')
        pg.goto('file://'+tmp);pg.evaluate('Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())]).then(()=>1)')
        z=pg.evaluate("""()=>{const m=document.querySelector('main'),i=document.querySelector('#in'),x=m.classList.contains('ix');
          const wide=()=>[...document.querySelectorAll('h1,.ban,table,.a,.ix .e')].some(e=>e.scrollWidth>e.clientWidth+1);
          const h=document.querySelector('h1');let f=parseFloat(getComputedStyle(h).fontSize);while(h.scrollWidth>h.clientWidth&&f>18)h.style.fontSize=(--f)+'px';
          for(let z=x?1.02:1.34;z>.6;z-=.02){document.body.style.setProperty('--z',z);document.body.style.setProperty('--lh',1.42);if(i.getBoundingClientRect().height<=m.clientHeight&&!wide())return z}return 0}""")
        im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB').resize((1167,1653))
        im.save(os.path.join(ROOT,'annex',name),quality=62,method=6);return z
    for d in D:
        if ONLY and d['id'] not in ONLY:continue
        n=len(d['pages']);last=None;h=''
        for i,(s,t,c,ban,tag,ti,ref,body) in enumerate(d['pages'],1):
            if s!=last and n<=20:h+=f'<h3>{s}</h3>';last=s
            h+=f'<div class=e><b>{i}</b><span>{t}</span><i class=t{c}>{tag}</i></div>'
        z=shot(f'<header style="padding-top:18px"><h1 style="font-size:32px;margin:0">{d["t"]}</h1><small style="text-transform:none;font:400 13px PS">{d["sub"]}</small></header><main class=ix><div id=in>{h}{"<p class=ft>"+d["foot"]+"</p>" if n<=20 else ""}</div></main><footer><span>Source: {d["src"]}<br>Unofficial study aid. The current company manuals always prevail.</span><span>Index</span></footer>',d['id']+'-01.webp','B')
        l=[[round(v,2) for v in r]+[i+1] for i,r in enumerate(pg.evaluate("[...document.querySelectorAll('.e')].map(e=>{const r=e.getBoundingClientRect();return [r.left/4.2,r.top/5.95,r.width/4.2,r.height/5.95]})"))]
        print(d['id'],'index',round(z,2))
        for i,(s,t,c,ban,tag,ti,ref,body) in enumerate(d['pages'],1):
            z=shot(f'<header><small>{s}</small><h1>{i}. {t}</h1></header><div class=ban>{ban}</div><main><div id=in>{body}</div></main><footer><span>{ref}<br>Unofficial study aid. The current company manuals always prevail.</span><span>{i} of {n}</span></footer>',f"{d['id']}-{i+1:02d}.webp",c)
            if z<.9:print('  small',d['id'],i,t,round(z,2))
        out.append(dict(t=d['t'],f=d['id'],p=['Index']+[f'{i}. {x[1]}' for i,x in enumerate(d['pages'],1)],c=[x[2] for x in d['pages']],g=[x[4] for x in d['pages']],k=[f"kt.{x[5]}" if isinstance(x[5],str) else f"kt.{d['kt']}.{x[5]}" for x in d['pages']],x=['']+[strip(x[3]+' '+x[7]+' '+x[6]) for x in d['pages']],l=l))
old=os.path.join(HERE,'pages.json');prev={x['f']:x for x in json.load(open(old))} if os.path.exists(old) else {};prev.update({x['f']:x for x in out});out=[prev[d['id']] for d in D]
json.dump(out,open(os.path.join(HERE,'pages.json'),'w'),ensure_ascii=False)
