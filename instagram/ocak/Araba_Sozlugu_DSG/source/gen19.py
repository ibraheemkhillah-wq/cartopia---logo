NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'; GRN='#22A55B'; ORG='#F5A623'
N=3
SP='<svg class="sp"><use href="#sp"/></svg>'
def eb(c): return f'<div class="eyebrow" style="color:{BLUE}">{SP}<span style="color:{NAVY}">ARABA SÖZLÜĞÜ</span></div><div class="count" style="color:{NAVY}">{c}</div>'
def bg(img,op=.26,bl=12,pos='50% 50%'):
    return f'<div class="bgS"></div><img src="{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};opacity:{op};filter:blur({bl}px) saturate(.55) brightness(1.4);transform:scale(1.08)">'
S=[]
# 1 cover
S.append(("D1",f'''<div class="bgS"></div>
<img src="dsg_cover.jpg" style="position:absolute;left:0;top:70px;width:1080px;height:1350px;object-fit:cover">
<div style="position:absolute;left:0;right:0;top:0;height:470px;background:linear-gradient(180deg,rgba(227,237,253,1) 0%,rgba(227,237,253,.95) 55%,rgba(227,237,253,0) 100%)"></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(0deg,rgba(227,237,253,.95),rgba(227,237,253,0))"></div>
{eb('KAYDIR →')}
<h1 class="nv" style="top:168px;font-size:112px">DSG şanzıman<br><span style="color:{BLUE}">nedir?</span></h1>
<div class="tagk">Çift kavramalı otomatik</div>'''))

# 2 how it works
lane=lambda name,gears,col,sub: f'''<div class="lane"><div class="lh" style="background:{col}"><b>{name}</b><span>{sub}</span></div>
<div class="gears">{"".join(f'<i style="border-color:{col};color:{col}">{g}</i>' for g in gears)}</div></div>'''
S.append(("D2",bg('dsg_cover.jpg')+f'''
{eb(f'2/{N}')}
<h1 class="nv" style="top:165px;font-size:84px">İki kavrama,<br><span style="color:{BLUE}">tek şanzıman</span></h1>
<div class="acr"><b>D</b>irect <b>S</b>hift <b>G</b>earbox <span>= Direkt vites değişimi</span></div>
{lane('Kavrama 1',['1','3','5','7'],BLUE,'Tek vitesler')}
{lane('Kavrama 2',['2','4','6','R'],NAVY,'Çift vitesler')}
<div class="how"><div class="hn">⚡</div><div><b>Sıradaki vites hep hazır bekler.</b><span>Biri bırakırken diğeri kavrar: geçiş kesintisiz ve milisaniyeler içinde olur.</span></div></div>'''))

# 3 pros / cons + sahibinden
pros=['Çok hızlı vites geçişi','Düşük yakıt tüketimi','Sportif ve konforlu sürüş']
cons=['Dur-kalkta titreme yapabilir','Bakımı ihmal edilmemeli','Arıza masrafı yüksek olabilir']
pc=lambda items,ok: "".join(f'<li><i class="{"ok" if ok else "wr"}">{"✓" if ok else "!"}</i>{t}</li>' for t in items)
S.append(("D3",bg('dsg_cover.jpg',.22)+f'''
{eb(f'3/{N}')}
<h1 class="nv" style="top:165px;font-size:84px">Artıları &amp;<br><span style="color:{BLUE}">dikkat edin</span></h1>
<div class="pcw"><div class="pcc"><h3 style="color:{GRN}">Artıları</h3><ul>{pc(pros,True)}</ul></div>
<div class="pcc"><h3 style="color:{ORG}">Dikkat</h3><ul>{pc(cons,False)}</ul></div></div>
<div class="tip">💡 Alırken <b>servis kayıtlarını</b> sorun ve <b>test sürüşü</b> yapın.</div>
<div class="sbn2">
  <div class="sbt"><span>Tüm araçlarımız Sahibinden'de!</span><div class="sbm">sahibinden<span>.com</span></div></div>
  <div class="sbb"><small>Otomatik vitesli araçlarımızı inceleyin</small><b>Cartopia Başakşehir</b></div>
</div>'''))

src=open('row2.html').read().split('</style>')[0]
extra=f'''
.tagk{{position:absolute;left:84px;top:420px;font:700 30px Poppins;color:#fff;background:{NAVY};padding:12px 28px;border-radius:999px;z-index:6}}
.acr{{position:absolute;left:84px;right:84px;top:380px;font:500 34px Poppins;color:{NAVY};z-index:5}}
.acr b{{color:{BLUE};font-weight:900;font-size:44px}}.acr span{{display:block;font:600 28px Poppins;color:#4A5875;margin-top:4px}}
.lane{{position:relative;margin:0 84px;height:150px;background:#fff;border-radius:34px;display:flex;align-items:center;gap:26px;padding:0 26px;box-shadow:0 16px 40px rgba(14,30,68,.12);z-index:5}}
.lane:first-of-type{{}}
.lh{{flex:none;width:270px;height:106px;border-radius:24px;color:#fff;display:flex;flex-direction:column;justify-content:center;padding-left:26px}}
.lh b{{font:italic 900 36px/1.1 Poppins}}.lh span{{font:600 22px Poppins;opacity:.85}}
.gears{{display:flex;gap:18px}}
.gears i{{width:96px;height:96px;border-radius:50%;border:6px solid;display:grid;place-items:center;font:italic 900 44px Poppins;background:#F4F8FF}}
.how{{position:absolute;left:84px;right:84px;top:900px;display:flex;gap:26px;align-items:center;background:{NAVY};color:#fff;border-radius:34px;padding:30px 34px;z-index:5}}
.hn{{flex:none;width:90px;height:90px;border-radius:50%;background:#FFE800;display:grid;place-items:center;font-size:46px}}
.how b{{display:block;font:800 34px/1.2 Poppins}}.how span{{display:block;font:500 26px/1.35 Poppins;opacity:.88;margin-top:6px}}
.pcw{{position:absolute;left:84px;right:84px;top:390px;display:grid;grid-template-columns:1fr 1fr;gap:22px;z-index:5}}
.pcc{{background:#fff;border-radius:34px;padding:28px 28px 22px;box-shadow:0 16px 40px rgba(14,30,68,.12)}}
.pcc h3{{font:italic 900 40px Poppins;margin-bottom:12px}}
.pcc ul{{list-style:none;padding:0;display:flex;flex-direction:column;gap:16px}}
.pcc li{{display:flex;gap:14px;align-items:flex-start;font:700 27px/1.25 Poppins;color:{NAVY}}}
.pcc li i{{flex:none;width:40px;height:40px;border-radius:50%;color:#fff;display:grid;place-items:center;font:900 22px Poppins;font-style:normal;margin-top:-2px}}

.tip{{position:absolute;left:84px;right:84px;top:762px;background:#fff;border:3px solid #C9D8F2;border-radius:24px;padding:12px 26px;white-space:nowrap;font:600 26px/1.3 Poppins;color:#2A3A5E;z-index:5}}.tip b{{color:{NAVY};font-weight:800}}
.ok{{background:{GRN}}}.wr{{background:{ORG}}}
.sbn2{{position:absolute;left:84px;right:84px;top:862px;height:270px;border-radius:36px;background:#FFE800;color:#1C1C1C;padding:28px 40px;display:flex;flex-direction:column;justify-content:space-between;z-index:5;box-shadow:0 24px 60px rgba(14,30,68,.28)}}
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
    if sid=='D2':
        body=body.replace('<div class="lane">','<div class="lane" style="position:absolute;left:0;right:0;top:530px">',1).replace('<div class="lane">','<div class="lane" style="position:absolute;left:0;right:0;top:705px">',1)
    out.append(f'<div class="post S" data-id="{sid}">{body}<div class="line"><svg style="color:{NAVY}"><use href="#sp"/></svg></div><img class="logo" src="logo_navy.png"></div>')
out.append('</body></html>')
open('dsg.html','w').write("\n".join(out)); print(len(S))
