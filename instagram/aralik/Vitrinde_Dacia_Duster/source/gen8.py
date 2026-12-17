NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'
N=9
SP='<svg class="sp"><use href="#sp"/></svg>'
def eb(c): return f'<div class="eyebrow">{SP}<span>VİTRİNDE</span></div><div class="count">{c}</div>'
def bg(img,op=.38,bl=14,pos='50% 50%'):
    return f'<div class="bgC"></div><img src="{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};opacity:{op};filter:blur({bl}px);transform:scale(1.08)">'
S=[]
# 1 cover — title on top, photo sheet rising from bottom
S.append(("D1",bg('du_34r.jpg',.4,16)+f'''
{eb('KAYDIR →')}
<div class="ttl" style="top:160px;font-size:56px;font-weight:700">2021 Dacia</div>
<div class="desc" style="top:172px;left:auto;right:84px;font-size:30px;font-weight:600;text-align:right">1.3 TCe · 150 hp</div>
<div class="mega" style="left:76px;top:205px;font-size:205px">DUSTER</div>
<div class="chips cv" style="top:440px;bottom:auto;gap:12px"><span class="pill">105.000 km</span><span class="pill">Otomatik</span><span class="pill">Değişensiz</span><span class="pill price">1.055.000 TL</span></div>
<img src="du_34r.jpg" style="position:absolute;left:0;top:540px;width:1080px;height:660px;object-fit:cover;object-position:50% 42%;border-radius:64px 64px 0 0;box-shadow:0 -20px 60px rgba(10,20,48,.35);z-index:3">'''))
# 2 exterior — two staggered landscape cards
S.append(("D2",bg('du_front.jpg')+f'''
{eb(f'2/{N}')}
<div class="ttl" style="top:170px;font-size:84px">Dış görünüm</div>
<div class="card" style="left:84px;top:300px;width:740px;height:400px"><img src="du_front.jpg" style="object-position:50% 55%"><span>Önden</span></div>
<div class="card" style="left:256px;top:690px;width:740px;height:400px"><img src="du_34l.jpg" style="object-position:50% 60%"><span style="left:auto;right:24px">Ön çapraz</span></div>'''))
# 3 gift — roof box
S.append(("D3",bg('du_34l.jpg',.36,14)+f'''
{eb(f'3/{N}')}
<div class="gtag">EKSTRA</div>
<div class="mega" style="left:80px;top:250px;font-size:190px">HEDİYE!</div>
<div class="ttl" style="top:470px;font-size:58px">Tavan bagaj kutusu</div>
<div class="desc" style="top:545px;font-size:30px">Bu Duster ile birlikte ücretsiz veriliyor.</div>
<div class="zoomc" style="left:250px;top:620px;width:500px;height:500px;background-image:url(du_front.jpg);background-size:150%;background-position:50% 0%"></div>
<div class="tagb" style="left:640px;top:1000px;transform:rotate(-4deg)">Yolculuğa hazır</div>'''))
# 4 cockpit — zoom bubbles
spots=[(223,460,210),(324,372,540),(580,696,870)]
lines="".join(f'<line x1="{x}" y1="{y}" x2="{c}" y2="812"/><circle cx="{x}" cy="{y}" r="14"/>' for x,y,c in spots)
bub=[('du_wheel.jpg','50% 50%','Direksiyon',210),('du_gauge.jpg','50% 52%','Gösterge',540),('du_gear.jpg','55% 40%','Otomatik vites',870)]
bb="".join(f'<div class="bub" style="left:{c-125}px"><img src="{im}" style="object-position:{p}"></div><div class="bubl" style="left:{c-150}px">{l}</div>' for im,p,l,c in bub)
S.append(("D4",bg('du_dash.jpg',.35,12)+f'''
<img src="du_dash.jpg" style="position:absolute;left:0;top:170px;width:1080px;height:600px;object-fit:cover;object-position:50% 55%;z-index:2">
{eb(f'4/{N}')}
<div class="tagb" style="left:84px;top:200px">Kokpit</div>
<svg class="zl" viewBox="0 0 1080 1350">{lines}</svg>
{bb}'''))
# 5 multimedia — tablet frame
S.append(("D5",bg('du_carplay.jpg',.34,12)+f'''
{eb(f'5/{N}')}
<div class="ttl" style="top:170px;font-size:84px">Tablet ekran</div>
<div class="desc" style="top:275px;font-size:30px">Büyük dokunmatik multimedya ekranı</div>
<div class="tablet"><div style="background-image:url(du_carplay.jpg);background-size:1688px 1266px;background-position:-401px -316px"></div></div>
<div class="feat"><div><b>Apple</b>CarPlay</div><div><b>Bluetooth</b>bağlantı</div><div><b>Geri görüş</b>kamerası</div></div>'''))
# 6 identity card
cells=[("Model yılı","2021"),("Kilometre","105.000"),("Motor","1.3 TCe"),("Güç","150 hp"),("Yakıt","Benzin"),("Vites","Otomatik"),("Kasa","SUV · 5 kapı"),("Çekiş","4x2 önden"),("Renk","Beyaz")]
cc="".join(f'<div><small>{a}</small><b>{b}</b></div>' for a,b in cells)
S.append(("D6",bg('du_34l.jpg',.32,10)+f'''
{eb(f'6/{N}')}
<div class="ttl" style="top:170px;font-size:84px">Teknik bilgiler</div>
<div class="idc"><div class="idh"><span>ARAÇ KİMLİĞİ</span><b>Dacia Duster 1.3 TCe Comfort</b></div><div class="idg">{cc}</div></div>'''))
# 7 equipment — two-column checklist
eq=["Tablet ekran multimedya","Apple CarPlay","Geri görüş kamerası","Bluetooth","Hız sabitleme","Hız sınırlama","Yol bilgisayarı","LED ön farlar","Gündüz LED farlar","Yokuş kalkış desteği","Eco sürüş modu","Start-Stop","Elektrikli ön camlar"]
ll="".join(f'<div><i>✓</i>{e}</div>' for e in eq)+'<div class="hi"><i>+</i>Tavan bagaj kutusu</div>'
S.append(("D7",bg('du_seat.jpg',.34,12)+f'''
{eb(f'7/{N}')}
<div class="ttl" style="top:170px;font-size:84px">Donanım</div>
<div class="chk">{ll}</div>'''))
# 8 expertise
S.append(("D8",bg('du_front.jpg',.32,10)+f'''
{eb(f'8/{N}')}
<div class="ttl" style="top:170px;font-size:84px">Şeffaf Ekspertiz</div>
<div class="okp"><span><i>✓</i>Değişen parça yok</span><span><i>✓</i>Şase &amp; airbag hatasız</span></div>
<div class="tram"><small>TRAMER kaydı</small><b>12.656 TL</b></div>
<div class="paint" style="top:640px">
 <h4>Boya / Sök-tak</h4>
 <div><i></i><span><b>Ön kaput</b>Sök-tak</span></div>
 <div><i></i><span><b>Sol ön kapı</b>Lokal boyalı · sök-tak</span></div>
 <div><i></i><span><b>Sol ön çamurluk</b>Boyalı · sök-tak</span></div>
</div>'''))
# 9 price + contact + Sahibinden
S.append(("D9",bg('du_34r.jpg',.3,14)+f'''
{eb(f'{N}/{N}')}
<img src="du_front.jpg" style="position:absolute;left:84px;top:160px;width:912px;height:300px;object-fit:cover;object-position:50% 58%;border-radius:36px;border:8px solid #fff;box-shadow:0 20px 50px rgba(10,20,48,.35);z-index:3">
<div class="desc" style="top:490px;font-weight:600;font-size:30px">2021 Dacia Duster · Otomatik</div>
<div class="mega" style="left:80px;top:535px;font-size:150px">1.055.000<span style="font-size:70px"> TL</span></div>
<div class="gift">+ Tavan bagaj kutusu <b>HEDİYE</b></div>
<div class="desc" style="top:765px;font-size:26px">Katılım bankaları aracılığıyla uygun kredi imkânı</div>
<div class="c2"><div><small>WhatsApp</small><b>+90 555 575 50 80</b></div><div><small>Adres</small><b>Başakşehir · İstanbul</b></div></div>
<div class="sbn">
  <div class="sbl"><small>Sahibinden'de mağazamız</small><b>Cartopia Başakşehir</b></div>
  <div class="sbm">sahibinden<span>.com</span></div>
</div>'''))

src=open('row2.html').read().split('</style>')[0]
extra=f'''
.cv .pill{{font-size:26px;padding:12px 20px}}
.cv .pill.price{{font-size:32px}}
.tagb{{position:absolute;z-index:6;padding:14px 28px;border-radius:999px;background:#fff;color:#1A3060;font-size:30px;font-weight:800;box-shadow:0 12px 30px rgba(10,20,48,.25)}}
.card{{position:absolute;border-radius:40px;overflow:hidden;border:10px solid #fff;box-shadow:0 30px 70px rgba(10,20,48,.4);z-index:3}}
.card img{{width:100%;height:100%;object-fit:cover}}
.card span{{position:absolute;left:24px;bottom:24px;background:{NAVY};color:#fff;font-weight:800;font-size:28px;padding:12px 24px;border-radius:999px}}
.gtag{{position:absolute;left:84px;top:180px;z-index:5;background:#fff;color:{BLUE};font-weight:900;letter-spacing:.2em;font-size:28px;padding:12px 26px;border-radius:12px}}
.zoomc{{position:absolute;border-radius:50%;border:12px solid #fff;box-shadow:0 30px 70px rgba(10,20,48,.4);background-repeat:no-repeat;z-index:3}}
.zl{{position:absolute;inset:0;width:1080px;height:1350px;z-index:4}}
.zl line{{stroke:#fff;stroke-width:4;stroke-dasharray:10 10}}
.zl circle{{fill:#fff;stroke:rgba(255,255,255,.4);stroke-width:14}}
.bub{{position:absolute;top:812px;width:250px;height:250px;border-radius:50%;overflow:hidden;border:10px solid #fff;box-shadow:0 20px 50px rgba(10,20,48,.4);z-index:5}}
.bub img{{width:100%;height:100%;object-fit:cover}}
.bubl{{position:absolute;top:1080px;width:300px;text-align:center;font-size:30px;font-weight:800;z-index:5}}
.tablet{{position:absolute;left:84px;top:360px;width:912px;height:456px;background:#0b0f19;border-radius:44px;padding:18px;box-shadow:0 30px 70px rgba(10,20,48,.45);z-index:3}}
.tablet div{{width:876px;height:420px;border-radius:28px;background-repeat:no-repeat}}
.feat{{position:absolute;left:84px;right:84px;top:870px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;z-index:5}}
.feat div{{background:rgba(255,255,255,.96);color:{NAVY};border-radius:30px;padding:26px 24px;display:flex;flex-direction:column;font-size:26px;color:#596173;box-shadow:0 16px 40px rgba(10,20,48,.25)}}
.feat b{{font-size:38px;font-weight:900;font-style:italic;color:{NAVY}}}
.idc{{position:absolute;left:84px;right:84px;top:300px;background:#fff;border-radius:40px;overflow:hidden;color:{NAVY};box-shadow:0 30px 70px rgba(10,20,48,.4);z-index:5}}
.idh{{background:linear-gradient(90deg,{NAVY},{BLUE});color:#fff;padding:30px 40px;display:flex;flex-direction:column}}
.idh span{{font-size:22px;letter-spacing:.2em;font-weight:600;opacity:.8}}
.idh b{{font-size:38px;font-weight:800}}
.idg{{display:grid;grid-template-columns:1fr 1fr 1fr}}
.idg div{{padding:32px 30px;border-right:2px solid #E3EBF8;border-bottom:2px solid #E3EBF8;display:flex;flex-direction:column}}
.idg div:nth-child(3n){{border-right:0}}
.idg div:nth-last-child(-n+3){{border-bottom:0}}
.idg small{{font-size:24px;color:#596173;font-weight:500}}
.idg b{{font-size:38px;font-weight:900;font-style:italic;white-space:nowrap}}
.chk{{position:absolute;left:84px;right:84px;top:310px;display:grid;grid-template-columns:1fr 1fr;column-gap:28px;row-gap:18px;z-index:5}}
.chk div{{display:flex;align-items:center;gap:16px;font-size:29px;font-weight:700;padding:18px 20px;border-radius:24px;background:rgba(14,30,68,.55)}}
.chk i{{flex:none;width:44px;height:44px;border-radius:50%;background:#fff;color:{BLUE};display:grid;place-items:center;font-style:normal;font-size:24px;font-weight:900}}
.chk .hi{{background:#fff;color:{NAVY}}}
.chk .hi i{{background:{BLUE};color:#fff}}
.okp{{position:absolute;left:84px;right:84px;top:300px;display:flex;gap:18px;z-index:5}}
.okp span{{flex:1;display:flex;align-items:center;gap:16px;background:#fff;color:{NAVY};border-radius:28px;padding:24px 24px;font-size:30px;font-weight:800;box-shadow:0 16px 40px rgba(10,20,48,.25)}}
.okp i{{flex:none;width:52px;height:52px;border-radius:50%;background:linear-gradient(135deg,{BRIGHT},{BLUE});color:#fff;display:grid;place-items:center;font-style:normal;font-size:28px}}
.tram{{position:absolute;left:84px;right:84px;top:440px;height:160px;border-radius:32px;background:linear-gradient(90deg,{BRIGHT},{BLUE});border:3px solid rgba(255,255,255,.6);display:flex;align-items:center;justify-content:space-between;padding:0 44px;z-index:5;box-shadow:0 16px 40px rgba(10,20,48,.25)}}
.tram small{{font-size:32px;font-weight:600}}
.tram b{{font-size:72px;font-weight:900;font-style:italic}}
.paint{{position:absolute;left:84px;right:84px;background:rgba(14,30,68,.88);border-radius:36px;padding:30px 40px;z-index:5;box-shadow:0 20px 50px rgba(10,20,48,.3)}}
.paint h4{{margin:0 0 14px;font-size:28px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;opacity:.8}}
.paint div{{display:flex;align-items:center;gap:22px;padding:18px 0;border-top:2px solid rgba(255,255,255,.12)}}
.paint i{{flex:none;width:22px;height:22px;border-radius:50%;background:#F5A623}}
.paint span{{display:flex;flex-direction:column;font-size:27px;opacity:.95}}
.paint b{{font-size:36px;font-weight:800}}
.gift{{position:absolute;left:84px;top:695px;z-index:5;background:#fff;color:{NAVY};font-size:30px;font-weight:600;padding:12px 26px;border-radius:999px}}
.gift b{{color:{BLUE};font-weight:900}}
.c2{{position:absolute;left:84px;right:84px;top:830px;display:grid;grid-template-columns:1fr 1fr;gap:20px;z-index:5}}
.c2 div{{background:rgba(255,255,255,.96);color:{NAVY};border-radius:28px;padding:22px 30px;display:flex;flex-direction:column}}
.c2 small{{font-size:22px;color:#596173;font-weight:500}}
.c2 b{{font-size:34px;font-weight:800}}
.sbn{{position:absolute;left:84px;right:84px;top:990px;height:145px;border-radius:32px;background:#FFE800;color:#1C1C1C;display:flex;align-items:center;justify-content:space-between;padding:0 40px;z-index:5;box-shadow:0 20px 50px rgba(10,20,48,.35)}}
.sbl{{display:flex;flex-direction:column}}
.sbl small{{font-size:24px;font-weight:600;opacity:.75}}
.sbl b{{font-size:44px;font-weight:900;font-style:italic;line-height:1.1}}
.sbm{{background:#1C1C1C;color:#FFE800;font-size:34px;font-weight:800;padding:18px 26px;border-radius:18px}}
.sbm span{{font-weight:500;opacity:.85}}
'''
out=[src+extra+'</style></head><body>\n<svg width="0" height="0" style="position:absolute"><symbol id="sp" viewBox="0 0 24 24"><path d="M12 0C12.9 6.6 17.4 11.1 24 12 17.4 12.9 12.9 17.4 12 24 11.1 17.4 6.6 12.9 0 12 6.6 11.1 11.1 6.6 12 0Z" fill="currentColor"/></symbol></svg>']
for sid,body in S:
    out.append(f'<div class="post C" data-id="{sid}">{body}<div class="line"><svg style="color:#fff"><use href="#sp"/></svg></div><img class="logo" src="logo_white.png"></div>')
out.append('</body></html>')
open('duster.html','w').write("\n".join(out)); print(len(S))
