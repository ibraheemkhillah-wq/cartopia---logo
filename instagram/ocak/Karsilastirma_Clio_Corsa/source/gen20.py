NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'; GRN='#22A55B'; YEL='#FFE800'
N=4
SP='<svg class="sp"><use href="#sp"/></svg>'
def eb(c): return f'<div class="eyebrow">{SP}<span>KARŞILAŞTIRMA</span></div><div class="count">{c}</div>'
def bg(img,op=.34,bl=16,pos='50% 50%'):
    return f'<div class="bgC"></div><img src="{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};opacity:{op};filter:blur({bl}px);transform:scale(1.08)">'
VS='<div class="vs">VS</div>'
S=[]

# 1 cover: diagonal 4:3 cards + VS
S.append(("K1",bg('cl_hero.jpg',.30,18)+f'''
{eb('KAYDIR →')}
<h1 class="ct">Clio mu, <span>Corsa mı?</span></h1>
<div class="cc" style="left:84px;top:300px"><img src="cl_front.jpg" style="object-position:50% 55%"></div>
<div class="cnm" style="left:712px;top:420px"><small>2024</small><b>Renault<br>Clio</b><span>1.0 TCe · 90 hp</span></div>
<div class="cc" style="right:84px;top:690px"><img src="op_front.jpg" style="object-position:50% 55%"></div>
<div class="cnm" style="left:84px;top:810px"><small>2022</small><b>Opel<br>Corsa</b><span>1.2 Turbo · 100 hp</span></div>
<div class="vs" style="left:478px;top:648px;width:124px;height:124px;font-size:48px">VS</div>'''))

# 2 spec table
rows=[('Model yılı','2024','2022','L'),('Motor','1.0 TCe','1.2 Turbo',''),('Güç','90 hp','100 hp','R'),
      ('Vites','Otomatik','Otomatik',''),('Kilometre','63.000','105.000','L'),
      ('Değişen','Yok','Yok',''),('Boya','1 lokal','3 parça','L'),('TRAMER','2 bedelsiz','Kayıt yok','R')]
def cell(v,win): return f'<div class="{"w" if win else ""}">{v}{" <i>✓</i>" if win else ""}</div>'
tr="".join(f'<div class="tr"><span>{k}</span>{cell(a,w=="L")}{cell(b,w=="R")}</div>' for k,a,b,w in rows)
S.append(("K2",bg('cl_34l.jpg',.28,18)+f'''
{eb(f'2/{N}')}
<div class="tb">
 <div class="th"><span></span><div><img src="cl_front.jpg"><b>Clio</b></div><div><img src="op_front.jpg"><b>Corsa</b></div></div>
 {tr}
</div>
<div class="tnote"><i>✓</i> o satırda öne çıkan araç</div>'''))

# 3 who is it for
feat_c=['Daha yeni model (2024)','Düşük km: 63.000','Hız sabitleme, yokuş kalkış desteği']
feat_o=['Daha güçlü motor: 100 hp','TRAMER kaydı yok','Çarpışma önleyici, LED far, sürüş modları']
li=lambda xs:"".join(f'<li><i></i>{x}</li>' for x in xs)
S.append(("K3",bg('op_dash.jpg',.30,16)+f'''
{eb(f'3/{N}')}
<h1 class="ct2">Hangisi <span>size göre?</span></h1>
<div class="who2" style="top:330px"><img src="cl_dash.jpg"><div class="wb"><em>CLIO</em><b>Yeni ve az kilometreli olsun diyenlere</b><ul>{li(feat_c)}</ul></div></div>
<div class="who2" style="top:735px"><img src="op_dash.jpg" style="object-position:40% 50%"><div class="wb"><em class="o">CORSA</em><b>Güç ve temiz geçmiş arayanlara</b><ul>{li(feat_o)}</ul></div></div>'''))

# 4 prices + sahibinden
S.append(("K4",bg('op_34r.jpg',.30,16)+f'''
{eb(f'4/{N}')}
<h1 class="ct2">Fiyatlar</h1>
<div class="pc" style="left:84px"><img src="cl_hero.jpg" style="object-position:45% 60%"><div><small>2024 Renault Clio</small><b>1.180.000 <span>TL</span></b></div></div>
<div class="pc" style="right:84px"><img src="op_34r.jpg" style="object-position:50% 60%"><div><small>2022 Opel Corsa</small><b>1.080.000 <span>TL</span></b></div></div>
<div class="kred">Uygun kredi imkânı · Test sürüşü için DM / WhatsApp</div>
<div class="sbn2">
  <div class="sbt"><span>İki araç da Sahibinden'de!</span><div class="sbm">sahibinden<span>.com</span></div></div>
  <div class="sbb"><small>Ekspertiz bilgileriyle inceleyin</small><b>Cartopia Başakşehir</b></div>
</div>'''))

src=open('row2.html').read().split('</style>')[0]
extra=f'''
.ct{{position:absolute;left:0;right:0;top:165px;text-align:center;font:italic 900 92px/1 Poppins;z-index:5}}
.ct span{{color:#DCE9FF}}
.ct2{{position:absolute;left:84px;right:84px;top:165px;font:italic 900 88px/1 Poppins;z-index:5}}.ct2 span{{color:#DCE9FF}}
.cc{{position:absolute;width:600px;height:450px;border-radius:40px;overflow:hidden;border:8px solid rgba(255,255,255,.92);box-shadow:0 30px 70px rgba(14,30,68,.38);z-index:4}}
.cc.l{{top:290px}}.cc.r{{top:705px}}
.cc img{{width:100%;height:100%;object-fit:cover}}.cc.r .cn{{left:auto;right:24px}}
.cn{{position:absolute;left:24px;bottom:24px;display:flex;align-items:center;gap:12px;background:{NAVY};padding:10px 22px 10px 12px;border-radius:999px;box-shadow:0 10px 24px rgba(14,30,68,.35)}}
.cn small{{display:inline-block;font:800 22px Poppins;color:{NAVY};background:#fff;padding:4px 14px;border-radius:999px}}
.cn b{{font:italic 900 34px/1.1 Poppins}}
.vs{{position:absolute;width:140px;height:140px;border-radius:50%;background:{YEL};color:{NAVY};display:grid;place-items:center;font:italic 900 56px Poppins;border:8px solid #fff;z-index:6;box-shadow:0 0 0 12px rgba(255,255,255,.22),0 20px 40px rgba(14,30,68,.35)}}
.cnm{{position:absolute;width:290px;z-index:5}}.cnm small{{display:inline-block;font:800 24px Poppins;color:#0E1E44;background:#fff;padding:4px 16px;border-radius:999px}}.cnm b{{display:block;font:italic 900 62px/1 Poppins;margin-top:12px}}.cnm span{{display:block;font:600 25px Poppins;opacity:.9;margin-top:12px}}
.csub{{position:absolute;left:0;right:0;top:1085px;text-align:center;font:600 30px Poppins;z-index:5}}
.tb{{position:absolute;left:84px;right:84px;top:160px;background:#fff;color:{NAVY};border-radius:40px;overflow:hidden;box-shadow:0 30px 70px rgba(14,30,68,.35);z-index:5}}
.th,.tr{{display:grid;grid-template-columns:1.05fr 1fr 1fr;align-items:center}}
.th{{background:{NAVY};color:#fff;padding:18px 22px}}
.th div{{display:flex;flex-direction:column;align-items:center;gap:8px}}
.th img{{width:150px;height:96px;object-fit:cover;object-position:50% 62%;border-radius:18px;border:4px solid #fff}}
.th b{{font:italic 900 36px Poppins}}
.tr{{padding:0 22px;height:92px;border-bottom:2px solid #EEF2FA}}
.tr:nth-child(odd){{background:#F6F9FF}}
.tr span{{font:600 27px Poppins;color:#4A5875}}
.tr div{{text-align:center;font:800 30px Poppins}}
.tr div.w{{color:{BLUE}}}
.tr div i{{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%;background:{GRN};color:#fff;font:900 18px Poppins;font-style:normal;vertical-align:middle;margin-left:4px}}
.tnote{{position:absolute;left:84px;right:84px;top:1110px;font:600 26px Poppins;opacity:.95;z-index:5;text-align:center}}
.tnote i{{display:inline-grid;place-items:center;width:32px;height:32px;border-radius:50%;background:{GRN};font:900 17px Poppins;font-style:normal}}
.who2{{position:absolute;left:84px;right:84px;height:380px;background:#fff;color:{NAVY};border-radius:40px;overflow:hidden;display:flex;box-shadow:0 30px 70px rgba(14,30,68,.32);z-index:5}}
.who2 img{{flex:none;width:330px;height:100%;object-fit:cover}}
.wb{{padding:28px 30px;display:flex;flex-direction:column}}
.wb em{{align-self:flex-start;font:italic 900 26px Poppins;font-style:italic;color:#fff;background:{BLUE};padding:6px 18px;border-radius:999px;letter-spacing:.06em}}
.wb em.o{{background:{NAVY}}}
.wb b{{font:800 34px/1.15 Poppins;margin:14px 0 12px}}
.wb ul{{list-style:none;padding:0;display:flex;flex-direction:column;gap:10px}}
.wb li{{display:flex;gap:12px;align-items:flex-start;font:600 25px/1.25 Poppins;color:#2A3A5E}}
.wb li i{{flex:none;width:14px;height:14px;border-radius:50%;background:{BRIGHT};margin-top:9px}}
.pc{{position:absolute;top:300px;width:446px;background:#fff;color:{NAVY};border-radius:36px;overflow:hidden;box-shadow:0 30px 70px rgba(14,30,68,.32);z-index:5}}
.pc img{{display:block;width:100%;height:290px;object-fit:cover}}
.pc>div{{padding:20px 26px 24px}}
.pc small{{display:block;font:700 24px Poppins;color:#4A5875}}
.pc b{{display:block;font:italic 900 58px/1.1 Poppins;letter-spacing:-.02em;margin-top:4px}}.pc b span{{font-size:30px;color:{BLUE}}}
.kred{{position:absolute;left:84px;right:84px;top:780px;text-align:center;font:700 28px Poppins;z-index:5}}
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
open('kars.html','w').write("\n".join(out)); print(len(S))
