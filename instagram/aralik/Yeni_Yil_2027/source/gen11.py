NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'
import sys
BG=sys.argv[1] if len(sys.argv)>1 else 'ny_bg2.jpg'
SP='<svg class="sp"><use href="#sp"/></svg>'
def star(x,y,s,c,o=1): return f'<svg style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;color:{c};opacity:{o}"><use href="#sp"/></svg>'
drums=''.join(f'<div class="dr"><b>{d}</b></div>' for d in '202')
body=f'''<div class="bgS"></div>
<img src="{BG}" style="position:absolute;height:1700px;width:1360px;left:-200px;top:10px;object-fit:cover;filter:saturate(.95) brightness(1.05)">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(227,237,253,1) 0%,rgba(227,237,253,.96) 44%,rgba(227,237,253,.5) 52%,rgba(227,237,253,0) 58%,rgba(227,237,253,0) 80%,rgba(227,237,253,.95) 92%)"></div>
<div class="eyebrow" style="color:{BLUE}">{SP}<span style="color:{NAVY}">YENİ YIL</span></div><div class="count" style="color:{NAVY}">2026 → 2027</div>
{star(110,330,50,BRIGHT,.8)}{star(940,300,36,BLUE,.7)}{star(975,740,58,BRIGHT,.9)}{star(60,780,30,BLUE,.6)}
<div class="odo">{drums}<div class="dr hot"><i>6</i><b>7</b></div></div>
<div class="odl"><span></span>yeni yıl sayacı<span></span></div>
<h1 class="mu">Mutlu <em>Yıllar!</em></h1>
<p class="ms">Yeni yılda yeni kilometreler, hep açık yollar.</p>
<div class="thx"><b>Bize güvenen tüm müşterilerimize ve takipçilerimize teşekkürler.</b><span>Cartopia ailesi</span></div>'''
src=open('row2.html').read().split('</style>')[0]
extra=f'''
.post .eyebrow,.post .count{{top:240px}}
.post .line{{bottom:330px}}
.post .logo{{bottom:236px;height:70px}}
.odo{{position:absolute;left:0;right:0;top:400px;display:flex;justify-content:center;gap:18px}}
.dr{{position:relative;width:210px;height:310px;border-radius:30px;background:linear-gradient(180deg,#FFFFFF 0%,#EEF3FC 48%,#DDE7F8 52%,#FFFFFF 100%);box-shadow:0 24px 50px rgba(14,30,68,.18),inset 0 0 0 3px rgba(14,30,68,.06);overflow:hidden;display:grid;place-items:center}}
.dr b{{font:900 230px/1 Poppins;color:{NAVY};letter-spacing:-6px}}
.dr:after{{content:"";position:absolute;left:0;right:0;top:50%;height:3px;background:rgba(14,30,68,.12)}}
.dr.hot{{background:linear-gradient(180deg,{BRIGHT} 0%,{BLUE} 100%);box-shadow:0 26px 60px rgba(62,106,179,.5)}}
.dr.hot b{{color:#fff;position:relative;top:52px}}
.dr.hot i{{position:absolute;left:0;right:0;top:-128px;text-align:center;-webkit-mask-image:linear-gradient(180deg,transparent 55%,#000 100%);font:italic 900 230px/1 Poppins;font-style:normal;color:#fff;opacity:.7;letter-spacing:-6px}}
.dr.hot:before{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.25),rgba(255,255,255,0) 30%,rgba(0,0,0,0) 70%,rgba(0,0,0,.12));z-index:2}}
.dr.hot:after{{background:rgba(255,255,255,.25)}}
.odl{{position:absolute;left:0;right:0;top:745px;display:flex;align-items:center;justify-content:center;gap:20px;font:700 26px Poppins;letter-spacing:8px;text-transform:uppercase;color:{BLUE}}}
.odl span{{width:120px;height:3px;background:{BLUE};opacity:.5;border-radius:2px}}
.mu{{position:absolute;left:0;right:0;top:805px;text-align:center;margin:0;font:italic 900 136px/1 Poppins;color:{NAVY};letter-spacing:-2px}}
.mu em{{background:linear-gradient(90deg,{BLUE},{BRIGHT});-webkit-background-clip:text;color:transparent;padding-right:12px}}
.ms{{position:absolute;left:0;right:0;top:960px;text-align:center;margin:0;font:600 36px Poppins;color:{NAVY};opacity:.85}}
.thx{{position:absolute;left:90px;right:90px;top:1395px;background:rgba(255,255,255,.85);backdrop-filter:blur(10px);border-radius:30px;padding:18px 30px;text-align:center;box-shadow:0 16px 40px rgba(14,30,68,.14)}}
.thx b{{display:block;font:700 28px/1.35 Poppins;color:{NAVY}}}
.thx span{{display:block;margin-top:6px;font:italic 800 28px Poppins;color:{BLUE}}}
'''
out=[src+extra+'</style></head><body>\n<svg width="0" height="0" style="position:absolute"><symbol id="sp" viewBox="0 0 24 24"><path d="M12 0C12.9 6.6 17.4 11.1 24 12 17.4 12.9 12.9 17.4 12 24 11.1 17.4 6.6 12.9 0 12 6.6 11.1 11.1 6.6 12 0Z" fill="currentColor"/></symbol></svg>']
out.append(f'<div class="post S" data-id="NYS" style="height:1920px">{body}<div class="line"><svg style="color:{NAVY}"><use href="#sp"/></svg></div><img class="logo" src="logo_navy.png"></div>')
out.append('</body></html>')
open('ny_story.html','w').write("\n".join(out))
