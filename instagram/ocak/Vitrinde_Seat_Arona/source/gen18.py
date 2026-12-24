NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'; GRN='#22A55B'
N=7
SP='<svg class="sp"><use href="#sp"/></svg>'
def eb(c): return f'<div class="eyebrow">{SP}<span>VİTRİNDE</span></div><div class="count">{c}</div>'
def bg(img,op=.36,bl=14,pos='50% 50%'):
    return f'<div class="bgC"></div><img src="{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};opacity:{op};filter:blur({bl}px);transform:scale(1.08)">'
CHK='<svg viewBox="0 0 24 24" width="100%" height="100%" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
S=[]

# 1 — cover: arch window + rotating seal
seal_txt='HATASIZ • BOYASIZ • DEĞİŞENSİZ • '
S.append(("A1",bg('front.jpg',.34,16)+f'''
{eb('KAYDIR →')}
<div class="arch"><img src="front.jpg" style="object-position:50% 62%;transform:scale(1.14);transform-origin:50% 62%"></div>
<div class="seal"><svg viewBox="0 0 200 200"><defs><path id="cp" d="M100,100 m-74,0 a74,74 0 1,1 148,0 a74,74 0 1,1 -148,0"/></defs>
<text font-family="Poppins" font-weight="800" font-size="17.2" letter-spacing="1.2" fill="{NAVY}"><textPath href="#cp">{seal_txt}</textPath></text></svg>
<div class="sealc"><b>2024</b><span>MODEL</span></div></div>
<h1 class="cvt">SEAT <span>Arona</span></h1>
<div class="cvs">1.0 EcoTSI Xperience · Otomatik · 51.000 km</div>'''))

# 2 — stacked giant words
words=['HATASIZ','BOYASIZ','DEĞİŞENSİZ']
rows="".join(f'<div class="gw" style="top:{205+i*150}px"><b>{w}</b><i>{CHK}</i></div>' for i,w in enumerate(words))
S.append(("A2",bg('front.jpg',.30,12)+f'''
{eb(f'2/{N}')}
{rows}
<div class="gnote"><div class="gl">Mekanik &amp; Ekspertiz</div><div class="gt">Şase, airbag ve önemli yerlerinde <b>hatasız</b>.</div>
<div class="gtr"><span>TRAMER kaydı</span><b>15.973 TL</b><em>Şeffaf bilgi</em></div></div>'''))

# 3 — speedometer gauge
import math
cx,cy,r=410,410,330
ticks=""
for k in range(0,11):
    a=math.radians(180-k*18); x1=cx+r*math.cos(a); y1=cy-r*math.sin(a); L=36 if k%5==0 else 22
    x2=cx+(r-L)*math.cos(a); y2=cy-(r-L)*math.sin(a)
    ticks+=f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="{6 if k%5==0 else 4}" stroke-linecap="round" opacity=".9"/>'
frac=.26
ang=math.radians(180-frac*180); nx=cx+(r-70)*math.cos(ang); ny=cy-(r-70)*math.sin(ang)
ex=cx+(r+26)*math.cos(ang); ey=cy-(r+26)*math.sin(ang)
gauge=f'''<svg viewBox="0 0 820 470" width="820" height="470">
<defs><linearGradient id="gg" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#BFD6FF"/></linearGradient></defs>
<path d="M{cx-r-26},{cy} A{r+26},{r+26} 0 0 1 {cx+r+26},{cy}" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="26" stroke-linecap="round"/>
<path d="M{cx-r-26},{cy} A{r+26},{r+26} 0 0 1 {ex:.1f},{ey:.1f}" fill="none" stroke="url(#gg)" stroke-width="26" stroke-linecap="round"/>
{ticks}
<circle cx="{ex:.1f}" cy="{ey:.1f}" r="30" fill="#FFE800" stroke="#fff" stroke-width="8"/>
</svg>'''
stats=[('116','HP güç'),('1.0','EcoTSI benzin'),('OTO','şanzıman')]
st="".join(f'<div class="gs"><b>{a}</b><span>{b}</span></div>' for a,b in stats)
S.append(("A3",bg('wheel.jpg',.34,12)+f'''
{eb(f'3/{N}')}
<h1 class="nv2" style="top:168px">Sayılarla <span>Arona</span></h1>
<div class="gauge">{gauge}<div class="gval"><b>51.000</b><span>KİLOMETRE</span></div></div>
<div class="gstats">{st}</div>
<div class="gsub">SUV · 5 kapı · Önden çekiş · Gri</div>'''))

# 4 — polaroids
pol=[('wheel.jpg','50% 40%','Dijital kokpit',-6,'left:60px;top:290px'),
     ('cam.jpg','50% 45%','Geri görüş kamerası',5,'right:60px;top:400px'),
     ('media.jpg','50% 45%','Multimedya ekranı',-2,'left:110px;top:740px')]
pp="".join(f'<div class="pol" style="{pos};transform:rotate({rot}deg)"><img src="{im}" style="object-position:{op}"><span>{cap}</span></div>' for im,op,cap,rot,pos in pol)
S.append(("A4",bg('dash.jpg',.32,14)+f'''
{eb(f'4/{N}')}
<h1 class="nv2" style="top:168px">Akıllı <span>kabin</span></h1>
{pp}'''))

# 5 — capsule photo + stepper
feats=['360° park sensörü','Geri görüş kamerası','Otomatik park','Çarpışma önleyici','Tabela okuyucu','Yokuş kalkış desteği','Anahtarsız giriş &amp; çalıştırma','Elektrikli katlanır aynalar']
fl="".join(f'<div class="stp"><i></i><span>{f}</span></div>' for f in feats)
S.append(("A5",bg('gear.jpg',.30,14)+f'''
{eb(f'5/{N}')}
<h1 class="nv2" style="top:168px">Güvenlik <span>&amp; konfor</span></h1>
<div class="caps"><img src="gear.jpg" style="object-position:42% 50%"></div>
<div class="stl">{fl}</div>'''))

# 6 — split with handle
S.append(("A6",bg('fseat.jpg',.30,14)+f'''
{eb(f'6/{N}')}
<h1 class="nv2" style="top:168px">Kabin <span>&amp; bagaj</span></h1>
<div class="split"><div class="sh l"><img src="fseat.jpg" style="object-position:50% 55%"><em>KABİN</em></div>
<div class="sh r"><img src="bagaj.jpg" style="object-position:50% 50%"><em>BAGAJ</em></div>
<div class="handle"><svg viewBox="0 0 48 48" width="56" height="56" fill="none" stroke="{BLUE}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 14l-10 10 10 10M30 14l10 10-10 10"/></svg></div></div>'''))

# 7 — hanging price tag + sahibinden
S.append(("A7",bg('f34.jpg',.32,14)+f'''
{eb(f'7/{N}')}
<svg class="str" viewBox="0 0 1080 300" width="1080" height="300"><path d="M540 0 C 540 60, 470 120, 330 214" stroke="rgba(255,255,255,.85)" stroke-width="5" fill="none"/></svg>
<div class="tag"><i class="hole"></i>
<div class="tk">SEAT Arona · 2024</div><div class="tp">1.550.000 <span>TL</span></div>
<div class="tc2"><span>Uygun kredi imkânı</span><span>Test sürüşü için DM / WhatsApp</span></div></div>
<div class="sbn2">
  <div class="sbt"><span>Tüm araçlarımız Sahibinden'de!</span><div class="sbm">sahibinden<span>.com</span></div></div>
  <div class="sbb"><small>Arayın, ilanı inceleyin</small><b>Cartopia Başakşehir</b></div>
</div>'''))

src=open('row2.html').read().split('</style>')[0]
extra=f'''
.arch{{position:absolute;left:84px;right:84px;top:160px;height:720px;border-radius:456px 456px 44px 44px/330px 330px 44px 44px;overflow:hidden;border:8px solid rgba(255,255,255,.92);box-shadow:0 40px 80px rgba(14,30,68,.35);z-index:3}}
.arch img{{width:100%;height:100%;object-fit:cover;display:block}}
.seal{{position:absolute;right:56px;top:150px;width:230px;height:230px;border-radius:50%;background:#FFE800;z-index:6;box-shadow:0 20px 50px rgba(14,30,68,.35);transform:rotate(-12deg)}}
.seal svg{{position:absolute;inset:0;width:100%;height:100%}}
.sealc{{position:absolute;inset:52px;border-radius:50%;background:{NAVY};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.sealc b{{font:italic 900 46px/1 Poppins}}.sealc span{{font:700 16px Poppins;letter-spacing:.2em;opacity:.8;margin-top:4px}}
.cvt{{position:absolute;left:84px;top:915px;font:italic 900 118px/1 Poppins;letter-spacing:-.02em;z-index:5}}
.cvt span{{color:#DCE9FF}}
.cvs{{position:absolute;left:88px;top:1050px;font:600 32px Poppins;opacity:.95;z-index:5}}
.gw{{position:absolute;left:84px;right:84px;height:132px;display:flex;align-items:center;justify-content:space-between;border-bottom:3px solid rgba(255,255,255,.35);z-index:5}}
.gw b{{font:italic 900 120px/1 Poppins;letter-spacing:-.02em;text-shadow:0 14px 40px rgba(14,30,68,.3)}}
.gw i{{flex:none;width:96px;height:96px;border-radius:50%;background:{GRN};padding:16px;box-shadow:0 0 0 8px rgba(255,255,255,.25)}}
.gnote{{position:absolute;left:84px;right:84px;top:700px;background:#fff;color:{NAVY};border-radius:40px;padding:34px 40px;box-shadow:0 30px 70px rgba(14,30,68,.3);z-index:5}}
.gl{{font:800 24px Poppins;letter-spacing:.14em;color:{BLUE};text-transform:uppercase}}
.gt{{font:600 40px/1.25 Poppins;margin-top:10px}}.gt b{{color:{GRN};font-weight:800}}
.gtr{{display:flex;align-items:center;gap:20px;margin-top:24px;padding-top:22px;border-top:3px dashed #E3EBF8}}
.gtr span{{font:600 30px Poppins;color:#4A5875}}.gtr b{{font:900 40px Poppins}}
.gtr em{{margin-left:auto;font:700 22px Poppins;font-style:normal;color:#fff;background:{BLUE};padding:8px 18px;border-radius:999px}}
.nv2{{position:absolute;left:84px;right:84px;font:italic 900 88px/1.02 Poppins;z-index:5}}
.nv2 span{{color:#DCE9FF}}
.gauge{{position:absolute;left:130px;top:330px;width:820px;height:470px;z-index:5}}
.gval{{position:absolute;left:0;right:0;top:215px;text-align:center}}
.gval b{{display:block;font:italic 900 112px/1 Poppins;letter-spacing:-.02em}}
.gval span{{display:block;font:700 26px Poppins;letter-spacing:.3em;opacity:.85;margin-top:6px}}
.gstats{{position:absolute;left:84px;right:84px;top:850px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;z-index:5}}
.gs{{background:#fff;color:{NAVY};border-radius:32px;padding:24px 10px;text-align:center;box-shadow:0 20px 50px rgba(14,30,68,.25)}}
.gs b{{display:block;font:italic 900 64px/1 Poppins;color:{BLUE}}}.gs span{{display:block;font:700 26px Poppins;margin-top:8px}}
.gsub{{position:absolute;left:84px;right:84px;top:1068px;text-align:center;font:600 30px Poppins;opacity:.95;z-index:5}}
.pol{{position:absolute;width:450px;background:#fff;padding:18px 18px 0;border-radius:10px;box-shadow:0 30px 60px rgba(14,30,68,.38);z-index:5}}
.pol img{{display:block;width:100%;height:300px;object-fit:cover;border-radius:4px}}
.pol span{{display:block;height:84px;font:italic 800 32px/84px Poppins;color:{NAVY};text-align:center}}
.caps{{position:absolute;left:84px;top:330px;width:380px;height:790px;border-radius:190px;overflow:hidden;border:8px solid rgba(255,255,255,.92);box-shadow:0 30px 70px rgba(14,30,68,.35);z-index:5}}
.caps img{{width:100%;height:100%;object-fit:cover}}
.stl{{position:absolute;left:510px;right:70px;top:330px;height:790px;display:flex;flex-direction:column;justify-content:space-between;z-index:5}}
.stl:before{{content:"";position:absolute;left:17px;top:30px;bottom:30px;width:4px;background:rgba(255,255,255,.5);border-radius:2px}}
.stp{{position:relative;display:flex;align-items:center;gap:24px;min-height:78px}}
.stp i{{flex:none;width:38px;height:38px;border-radius:50%;background:#fff;box-shadow:0 0 0 7px rgba(255,255,255,.25);position:relative}}
.stp i:after{{content:"";position:absolute;inset:11px;border-radius:50%;background:{BLUE}}}
.stp span{{font:700 31px/1.18 Poppins}}
.split{{position:absolute;left:84px;right:84px;top:330px;height:790px;border-radius:44px;overflow:hidden;border:8px solid rgba(255,255,255,.92);box-shadow:0 30px 70px rgba(14,30,68,.35);z-index:5;display:flex}}
.sh{{position:relative;flex:1;overflow:hidden}}.sh img{{width:100%;height:100%;object-fit:cover}}
.sh em{{position:absolute;bottom:30px;font:italic 900 40px Poppins;font-style:italic;color:{NAVY};background:#fff;padding:10px 26px;border-radius:999px;letter-spacing:.04em}}
.sh.l em{{left:30px}}.sh.r em{{right:30px}}
.sh.l{{border-right:5px solid #fff}}
.handle{{position:absolute;left:50%;top:50%;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 0 0 10px rgba(255,255,255,.3),0 20px 40px rgba(14,30,68,.35)}}
.str{{position:absolute;left:0;top:0;z-index:4}}
.tag{{position:absolute;left:110px;top:210px;width:860px;height:540px;background:#fff;color:{NAVY};border-radius:44px;transform:rotate(-4deg);box-shadow:0 40px 80px rgba(14,30,68,.38);z-index:5;padding:70px 60px 0 60px;clip-path:polygon(0 0,100% 0,100% 100%,0 100%)}}
.hole{{position:absolute;left:190px;top:22px;width:44px;height:44px;border-radius:50%;background:#3A6DC2;box-shadow:inset 0 4px 8px rgba(0,0,0,.25)}}
.tk{{font:800 30px Poppins;letter-spacing:.12em;color:{BLUE};text-transform:uppercase;margin-top:30px}}
.tp{{font:italic 900 126px/1 Poppins;letter-spacing:-.03em;margin-top:18px;white-space:nowrap}}
.tp span{{font-size:62px;color:{BLUE}}}
.tc2{{display:flex;flex-direction:column;gap:14px;margin-top:36px}}
.tc2 span{{align-self:flex-start;font:700 30px Poppins;background:#EEF4FF;color:{NAVY};padding:12px 26px;border-radius:999px}}
.tc2 span:first-child{{background:{GRN};color:#fff}}
.sbn2{{position:absolute;left:84px;right:84px;top:862px;height:270px;border-radius:36px;background:#FFE800;color:#1C1C1C;padding:28px 40px;display:flex;flex-direction:column;justify-content:space-between;z-index:6;box-shadow:0 24px 60px rgba(14,30,68,.28)}}
.sbt{{display:flex;align-items:center;justify-content:space-between}}
.sbt>span{{font-size:30px;font-weight:800}}
.sbm{{background:#1C1C1C;color:#FFE800;font-size:34px;font-weight:800;padding:14px 24px;border-radius:16px}}
.sbm span{{font-weight:500;opacity:.85}}
.sbb{{display:flex;flex-direction:column}}
.sbb small{{font-size:26px;font-weight:600;opacity:.7}}
.sbb b{{font-size:64px;font-weight:900;font-style:italic;line-height:1.1}}
'''
out=[src+extra+'</style></head><body>\n<svg width="0" height="0" style="position:absolute"><symbol id="sp" viewBox="0 0 24 24"><path d="M12 0C12.9 6.6 17.4 11.1 24 12 17.4 12.9 12.9 17.4 12 24 11.1 17.4 6.6 12.9 0 12 6.6 11.1 11.1 6.6 12 0Z" fill="currentColor"/></symbol></svg>']
for sid,body in S:
    out.append(f'<div class="post C" data-id="{sid}">{body}<div class="line"><svg><use href="#sp"/></svg></div><img class="logo" src="logo_white.png"></div>')
out.append('</body></html>')
open('arona.html','w').write("\n".join(out)); print(len(S))
