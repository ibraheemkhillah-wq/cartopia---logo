import sys
NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'
PRICE='1.080.000 TL'
N=10
SP='<svg class="sp"><use href="#sp"/></svg>'
def eb(c): return f'<div class="eyebrow">{SP}<span>VİTRİNDE</span></div><div class="count">{c}</div>'
def bg(img,op=.38,bl=14,pos='50% 50%'):
    return f'<div class="bgC"></div><img src="{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};opacity:{op};filter:blur({bl}px);transform:scale(1.08)">'
S=[]
# 1 cover — full-bleed photo, giant model name
S.append(("O1",bg('op_34r.jpg',.4,16)+f'''
<img src="op_34r.jpg" style="position:absolute;left:0;top:0;width:1080px;height:860px;object-fit:cover;object-position:50% 62%;-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent 100%)">
<div style="position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(180deg,rgba(14,30,68,.7),transparent);z-index:2"></div>
{eb('KAYDIR →')}
<div class="ttl" style="top:760px;font-size:60px;font-weight:700">2022 Opel</div>
<div class="mega" style="left:70px;top:820px;font-size:230px">CORSA</div>
<div class="desc" style="left:620px;top:785px;font-size:30px;font-weight:600;text-align:right;left:auto">1.2 T Edition · 100 hp</div>
<div class="chips cv" style="top:1050px;bottom:auto;gap:12px"><span class="pill">105.000 km</span><span class="pill">Otomatik</span><span class="pill">Değişensiz</span><span class="pill price">1.080.000 TL</span></div>'''))
# 2 exterior — full-bleed diagonal hero + two round insets
S.append(("O2",bg('op_front.jpg')+f'''
<img src="op_front.jpg" style="position:absolute;left:0;top:0;width:1080px;height:900px;object-fit:cover;object-position:50% 70%;clip-path:polygon(0 0,100% 0,100% 78%,0 100%);z-index:2">
<div style="position:absolute;left:0;right:0;top:0;height:240px;background:linear-gradient(180deg,rgba(14,30,68,.7),transparent);z-index:3"></div>
{eb(f'2/{N}')}
<img class="circ" src="op_34l.jpg" style="left:84px;top:760px;width:330px;height:330px;object-position:58% 60%;z-index:4">
<img class="circ" src="op_34r.jpg" style="left:440px;top:800px;width:270px;height:270px;object-position:40% 60%;z-index:4">
<div class="ttl" style="left:740px;right:60px;top:880px;font-size:64px">Her<br>açıdan</div>
<div class="desc" style="left:740px;right:40px;top:1020px;font-size:28px">Ön · sol · sağ</div>''')) 
# 3 cockpit — full-width photo with numbered hotspots
pins=[(209,421,1),(590,387,2),(577,698,3)]
pn="".join(f'<div class="pin" style="left:{x}px;top:{y}px">{n}</div>' for x,y,n in pins)
leg=[("Multifonksiyon direksiyon","Hız sabitleme · telefon · ses"),("Multimedya ekranı","Dokunmatik · Bluetooth · radyo"),("Otomatik vites","Sürüş modları · elektronik park freni")]
lg="".join(f'<div><i>{i+1}</i><span><b>{a}</b>{b}</span></div>' for i,(a,b) in enumerate(leg))
S.append(("O3",bg('op_dash.jpg',.35,12)+f'''
<img src="op_dash.jpg" style="position:absolute;left:0;top:170px;width:1080px;height:610px;object-fit:cover;object-position:50% 60%;z-index:2">
<div style="position:absolute;left:0;right:0;top:0;height:170px;background:transparent"></div>
{eb(f'3/{N}')}
{pn}
<div class="legend">{lg}</div>'''))
# 4 details — 2x2 mosaic
tiles=[('op_wheel.jpg','50% 28%','Gösterge paneli'),('op_gear.jpg','45% 50%','Otomatik vites'),('op_win.jpg','60% 55%','Otomatik camlar'),('op_screen.jpg','50% 40%','Dokunmatik ekran')]
tl="".join(f'<div class="tile"><img src="{im}" style="object-position:{p}"><span>{c}</span></div>' for im,p,c in tiles)
S.append(("O4",bg('op_wheel.jpg',.34,12)+f'''
{eb(f'4/{N}')}
<div class="ttl" style="top:170px;font-size:84px">Detaylar</div>
<div class="mosaic">{tl}</div>'''))
# 5 trunk & seats — circles
S.append(("O5",bg('op_trunk.jpg',.34,12)+f'''
{eb(f'5/{N}')}
<img class="circ" src="op_trunk.jpg" style="left:400px;top:200px;width:600px;height:600px;object-position:50% 55%">
<img class="circ" src="op_door.jpg" style="left:110px;top:640px;width:400px;height:400px;object-position:55% 75%">
<div class="ttl" style="top:250px;width:330px;font-size:72px">Bagaj<br>&amp; Kabin</div>
<div class="desc" style="top:470px;width:300px;font-size:30px">Ferah bagaj, temiz kumaş koltuklar</div>
<div class="tagb" style="left:600px;top:850px">Katlanır arka koltuk</div>
<div class="tagb" style="left:600px;top:950px">Bakımlı iç mekan</div>'''))
# 6 big numbers — identity
S.append(("O6",bg('op_34l.jpg',.32,10)+f'''
{eb(f'6/{N}')}
<div class="desc" style="top:190px;font-weight:600">Kilometre</div>
<div class="mega" style="left:80px;top:240px;font-size:220px">105.000</div>
<div class="ttl" style="top:470px;font-size:64px;font-style:normal;font-weight:700;opacity:.9">km</div>
<div class="big4" style="top:580px;grid-template-columns:1fr 1fr 1fr">
 <div><small>Model yılı</small><b>2022</b></div>
 <div><small>Yakıt</small><b>Benzin</b></div>
 <div><small>Vites</small><b>Otomatik</b></div>
 <div><small>Kasa</small><b style="font-size:38px">Hatchback 5 kapı</b></div>
 <div><small>Çekiş</small><b>Önden</b></div>
 <div><small>Renk</small><b>Siyah</b></div>
</div>'''))
# 7 performance — horsepower + bars
bars=[("0-100 km/s","10,8 sn",62),("Maksimum hız","192 km/s",80),("Yakıt tüketimi","3,9 – 5,1 lt / 100 km",45)]
br="".join(f'<div class="bar"><div class="bl"><span>{a}</span><b>{v}</b></div><div class="bt"><i style="width:{w}%"></i></div></div>' for a,v,w in bars)
S.append(("O7",bg('op_gear.jpg',.34,12)+f'''
{eb(f'7/{N}')}
<div class="desc" style="top:190px;font-weight:600">1.2 Turbo · 1199 cc</div>
<div class="mega" style="left:80px;top:240px;font-size:260px">100<span style="font-size:110px"> hp</span></div>
<div class="bars">{br}</div>'''))
# 8 equipment — tag cloud
eq=[("Çarpışma önleyici",1),("LED farlar",1),("Arka park sensörü",0),("Yokuş kalkış desteği",0),("Sürüş modları",1),("Start-Stop",0),("Multimedya ekranı",0),("Sis farları",0),("Elektronik park freni",0),("Multifonksiyonel direksiyon",0),("Otomatik kararan dikiz aynası",1),("Otomatik camlar",0),("Far yükseklik ayarı",0),("Lastik basınç sensörü",0)]
cl="".join(f'<span class="{"hi" if h else ""}">{e}</span>' for e,h in eq)
S.append(("O8",bg('op_dash.jpg',.34,12)+f'''
{eb(f'8/{N}')}
<div class="ttl" style="top:170px;font-size:84px">Donanım</div>
<div class="desc" style="top:275px;font-size:30px">Edition paketinde öne çıkanlar</div>
<div class="cloud">{cl}</div>'''))
# 9 expertise — stamps + paint card
S.append(("O9",bg('op_front.jpg',.32,10)+f'''
{eb(f'9/{N}')}
<div class="ttl" style="top:170px;font-size:84px">Şeffaf Ekspertiz</div>
<div class="stamps">
 <div><i>✓</i><b>Değişen<br>parça yok</b></div>
 <div><i>✓</i><b>TRAMER<br>kaydı yok</b></div>
 <div><i>✓</i><b>Şase &amp;<br>airbag hatasız</b></div>
</div>
<div class="paint">
 <h4>Boya bilgisi</h4>
 <div><i></i><span><b>Sağ arka çamurluk</b>Lokal boyalı</span></div>
 <div><i></i><span><b>Sağ ön kapı</b>Sök-tak boyalı</span></div>
 <div><i></i><span><b>Sağ ön &amp; orta iç direk</b>Lokal boyalı (kapıyla beraber)</span></div>
</div>'''))
# 10 ticket CTA
price_html=f'<b class="pr">{PRICE}</b>' if PRICE else '<b class="pr" style="font-size:64px">Fiyat için<br>bize yazın</b>'
S.append(("O7",bg('op_front.jpg',.3,14)+f'''
{eb(f'{N}/{N}')}
<img class="circ" src="op_front.jpg" style="left:320px;top:160px;width:440px;height:440px;object-position:50% 62%">
<div class="desc" style="top:1140px;display:none"></div>
<div class="ticket">
  <div class="tl"><small>2022 Opel Corsa · Otomatik</small>{price_html}<small style="margin:18px 0 0;font-size:22px;line-height:1.35">Katılım bankaları ile uygun kredi imkânı</small></div>
  <div class="tr">
    <div><small>WhatsApp</small><b>+90 555 575 50 80</b></div>
    <div><small>Adres</small><b>Başakşehir · İstanbul</b></div>
  </div>
</div>
<div class="sbn">
  <div class="sbl"><small>Sahibinden'de mağazamız</small><b>Cartopia Başakşehir</b></div>
  <div class="sbm">sahibinden<span>.com</span></div>
</div>'''))

src=open('row2.html').read().split('</style>')[0]
extra=f'''
.tagb{{position:absolute;z-index:5;padding:14px 28px;border-radius:999px;background:#fff;color:#1A3060;font-size:30px;font-weight:800;box-shadow:0 12px 30px rgba(10,20,48,.25)}}
.strip{{position:absolute;width:288px;height:760px;border-radius:144px;overflow:hidden;border:8px solid #fff;box-shadow:0 30px 70px rgba(10,20,48,.4);z-index:3}}
.strip img{{width:100%;height:100%;object-fit:cover}}
.strip span{{position:absolute;left:50%;bottom:44px;transform:translateX(-50%);white-space:nowrap;background:#fff;color:#1A3060;font-weight:800;font-size:26px;padding:10px 22px;border-radius:999px}}
.pin{{position:absolute;z-index:6;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:#fff;color:{BLUE};display:grid;place-items:center;font-size:38px;font-weight:900;box-shadow:0 0 0 12px rgba(255,255,255,.35),0 12px 30px rgba(0,0,0,.4)}}
.legend{{position:absolute;left:84px;right:84px;top:815px;display:flex;flex-direction:column;gap:16px;z-index:5}}
.legend div{{display:flex;align-items:center;gap:24px}}
.legend i{{flex:none;width:62px;height:62px;border-radius:50%;background:#fff;color:{BLUE};display:grid;place-items:center;font-style:normal;font-size:32px;font-weight:900}}
.legend span{{display:flex;flex-direction:column;font-size:25px;opacity:.95}}
.legend b{{font-size:34px;font-weight:800}}
.mosaic{{position:absolute;left:84px;right:84px;top:310px;display:grid;grid-template-columns:1fr 1fr;gap:22px}}
.tile{{position:relative;height:390px;border-radius:32px;overflow:hidden;border:6px solid rgba(255,255,255,.95);box-shadow:0 20px 50px rgba(10,20,48,.35)}}
.tile img{{width:100%;height:100%;object-fit:cover}}
.tile span{{position:absolute;left:18px;bottom:18px;background:rgba(14,30,68,.85);color:#fff;font-size:26px;font-weight:700;padding:10px 20px;border-radius:999px}}
.circ{{position:absolute;object-fit:cover;border-radius:50%;border:12px solid #fff;box-shadow:0 30px 70px rgba(10,20,48,.4);z-index:3}}
.big4{{position:absolute;left:84px;right:84px;top:640px;display:grid;grid-template-columns:1fr 1fr;gap:22px;z-index:5}}
.big4 div{{background:rgba(255,255,255,.96);color:{NAVY};border-radius:32px;padding:30px 36px;display:flex;flex-direction:column;box-shadow:0 16px 40px rgba(10,20,48,.25)}}
.big4 small{{font-size:26px;color:#596173;font-weight:500}}
.big4 b{{font-size:46px;font-weight:900;font-style:italic}}
.ticket{{position:absolute;left:84px;right:84px;top:630px;height:330px;display:flex;background:#fff;color:{NAVY};border-radius:36px;box-shadow:0 30px 70px rgba(10,20,48,.4);z-index:5}}
.ticket .tl{{width:430px;padding:44px 40px;display:flex;flex-direction:column;justify-content:center;background:linear-gradient(135deg,{BRIGHT},{BLUE});color:#fff;border-radius:36px 0 0 36px}}
.ticket .tl small{{font-size:24px;font-weight:600;opacity:.9;margin-bottom:14px}}
.ticket .pr{{font-size:56px;white-space:nowrap;font-weight:900;font-style:italic;line-height:1.05}}
.ticket .tr{{flex:1;padding:30px 40px;display:flex;flex-direction:column;justify-content:space-around;border-left:4px dashed #C9D6EE}}
.ticket .tr div{{display:flex;flex-direction:column}}
.ticket .tr small{{font-size:22px;color:#596173;font-weight:500}}
.ticket .tr b{{font-size:34px;font-weight:800}}
.cv .pill{{font-size:26px;padding:12px 20px}}
.cv .pill.price{{font-size:32px}}
.sbn{{position:absolute;left:84px;right:84px;top:985px;height:150px;border-radius:32px;background:#FFE800;color:#1C1C1C;display:flex;align-items:center;justify-content:space-between;padding:0 40px;z-index:5;box-shadow:0 20px 50px rgba(10,20,48,.35)}}
.sbl{{display:flex;flex-direction:column}}
.sbl small{{font-size:24px;font-weight:600;opacity:.75}}
.sbl b{{font-size:44px;font-weight:900;font-style:italic;line-height:1.1}}
.sbm{{background:#1C1C1C;color:#FFE800;font-size:34px;font-weight:800;letter-spacing:-.01em;padding:18px 26px;border-radius:18px}}
.sbm span{{font-weight:500;opacity:.85}}
.bars{{position:absolute;left:84px;right:84px;top:600px;display:flex;flex-direction:column;gap:26px;z-index:5}}
.bar{{background:rgba(255,255,255,.96);color:{NAVY};border-radius:30px;padding:26px 34px;box-shadow:0 16px 40px rgba(10,20,48,.25)}}
.bar .bl{{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:16px}}
.bar .bl span{{font-size:28px;color:#596173;font-weight:500}}
.bar .bl b{{font-size:40px;font-weight:900;font-style:italic}}
.bar .bt{{height:14px;border-radius:7px;background:#E3EBF8}}
.bar .bt i{{display:block;height:100%;border-radius:7px;background:linear-gradient(90deg,{BRIGHT},{BLUE})}}
.cloud{{position:absolute;left:84px;right:84px;top:360px;display:flex;flex-wrap:wrap;gap:18px;z-index:5}}
.cloud span{{padding:18px 28px;border-radius:999px;background:rgba(255,255,255,.95);color:{NAVY};font-size:31px;font-weight:700;box-shadow:0 10px 26px rgba(10,20,48,.22)}}
.cloud span.hi{{background:{NAVY};color:#fff;font-size:36px;font-weight:800;font-style:italic}}
.stamps{{position:absolute;left:84px;right:84px;top:320px;display:flex;justify-content:space-between;z-index:5}}
.stamps div{{width:290px;height:290px;border-radius:50%;background:#fff;color:{NAVY};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:8px solid rgba(255,255,255,.5);background-clip:padding-box;box-shadow:0 20px 50px rgba(10,20,48,.3)}}
.stamps i{{width:64px;height:64px;border-radius:50%;background:linear-gradient(135deg,{BRIGHT},{BLUE});color:#fff;display:grid;place-items:center;font-style:normal;font-size:34px;font-weight:900;margin-bottom:14px}}
.stamps b{{font-size:30px;font-weight:800;line-height:1.15}}
.paint{{position:absolute;left:84px;right:84px;top:660px;background:rgba(14,30,68,.88);border-radius:36px;padding:30px 40px;z-index:5;box-shadow:0 20px 50px rgba(10,20,48,.3)}}
.paint h4{{margin:0 0 14px;font-size:30px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;opacity:.8}}
.paint div{{display:flex;align-items:center;gap:22px;padding:16px 0;border-top:2px solid rgba(255,255,255,.12)}}
.paint i{{flex:none;width:22px;height:22px;border-radius:50%;background:#F5A623}}
.paint span{{display:flex;flex-direction:column;font-size:27px;opacity:.95}}
.paint b{{font-size:34px;font-weight:800}}
'''
out=[src+extra+'</style></head><body>\n<svg width="0" height="0" style="position:absolute"><symbol id="sp" viewBox="0 0 24 24"><path d="M12 0C12.9 6.6 17.4 11.1 24 12 17.4 12.9 12.9 17.4 12 24 11.1 17.4 6.6 12.9 0 12 6.6 11.1 11.1 6.6 12 0Z" fill="currentColor"/></symbol></svg>']
for sid,body in S:
    out.append(f'<div class="post C" data-id="{sid}">{body}<div class="line"><svg style="color:#fff"><use href="#sp"/></svg></div><img class="logo" src="logo_white.png"></div>')
out.append('</body></html>')
open('opel.html','w').write("\n".join(out)); print(len(S))
