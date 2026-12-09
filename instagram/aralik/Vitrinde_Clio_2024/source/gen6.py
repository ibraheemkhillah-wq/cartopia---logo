NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'
SP='<svg class="sp"><use href="#sp"/></svg>'
def eb(c): return f'<div class="eyebrow">{SP}<span>VİTRİNDE</span></div><div class="count">{c}</div>'
def bg(img,op=.38,bl=14,pos='50% 50%'):
    return f'<div class="bgC"></div><img src="{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};opacity:{op};filter:blur({bl}px);transform:scale(1.08)">'
S=[]
# 1 cover
S.append(("V1",bg('cl_hero.jpg',.4,16)+f'''
<img class="fadeimg" src="cl_hero.jpg" style="top:470px;height:800px;object-position:55% 60%">
{eb('KAYDIR →')}
<div class="ttl" style="top:160px;font-size:112px">2024<br>Renault Clio</div>
<div class="desc" style="top:420px;font-weight:600">1.0 TCe Equilibre · Otomatik</div>
<div class="chips" style="top:500px;bottom:auto"><span class="pill">63.000 km</span><span class="pill">Değişensiz</span><span class="pill price">1.180.000 TL</span></div>'''))
# 2 front – framed
S.append(("V2",bg('cl_front.jpg')+f'''
{eb('2/8')}
<img class="frame" src="cl_front.jpg" style="left:84px;top:170px;width:912px;height:880px;object-position:50% 55%">
<div class="tagb" style="left:120px;top:990px">Ön Görünüm</div>'''))
# 3 two angles stacked
S.append(("V3",bg('cl_34r.jpg')+f'''
{eb('3/8')}
<img class="frame" src="cl_34l.jpg" style="left:84px;top:170px;width:600px;height:450px;object-position:45% 60%;transform:rotate(-3deg)">
<img class="frame" src="cl_34r.jpg" style="left:390px;top:560px;width:620px;height:465px;object-position:55% 60%;transform:rotate(3deg)">
<div class="tagb" style="left:84px;top:1060px">Showroom'da, her açıdan</div>'''))
# 4 interior – dash big + seat inset
S.append(("V4",bg('cl_dash.jpg',.35,12)+f'''
{eb('4/8')}
<img class="frame" src="cl_dash.jpg" style="left:84px;top:170px;width:912px;height:640px;object-position:50% 40%">
<img class="frame" src="cl_seat.jpg" style="left:560px;top:700px;width:420px;height:340px;object-position:50% 45%;border-width:10px">
<div class="ttl" style="top:860px;left:84px;width:440px;font-size:76px">İç Mekan</div>
<div class="desc" style="top:960px;left:84px;width:440px;font-size:30px">Dijital gösterge · Otomatik vites · Multifonksiyon direksiyon</div>'''))
# 5 specs table
rows=[("Model Yılı","2024"),("Kilometre","63.000 km"),("Motor","1.0 TCe · 90 hp"),("Yakıt","Benzin"),("Vites","Otomatik"),("Kasa","Hatchback 5 kapı"),("Renk","Gri")]
tb="".join(f'<div class="row"><span>{a}</span><b>{b}</b></div>' for a,b in rows)
S.append(("V5",bg('cl_34l.jpg',.32,10)+f'''
{eb('5/8')}
<div class="ttl" style="top:170px;font-size:92px">Teknik Bilgiler</div>
<div class="card2">{tb}</div>'''))
# 6 equipment grid
eq=["Arka park sensörü","Yokuş kalkış desteği","Multifonksiyon direksiyon","Hız sabitleme","Hız sınırlama","Eco mod","Otomatik camlar","Yedek anahtar"]
gi="".join(f'<div><i>✓</i>{e}</div>' for e in eq)
S.append(("V6",bg('cl_seat.jpg',.34,12)+f'''
{eb('6/8')}
<div class="ttl" style="top:170px;font-size:92px">Donanım</div>
<div class="eqg">{gi}</div>
<div class="desc" style="top:1060px;font-size:30px">+ Sıfır, kullanılmamış yedek lastik</div>'''))
# 7 transparent ekspertiz
S.append(("V7",bg('cl_34r.jpg',.32,10)+f'''
{eb('7/8')}
<div class="ttl" style="top:170px;font-size:84px">Şeffaf Ekspertiz</div>
<div class="desc" style="top:280px">Ne varsa açıkça yazıyoruz.</div>
<div class="exp">
  <div class="ok"><i>✓</i><span><b>Değişen parça yok</b></span></div>
  <div class="ok"><i>✓</i><span><b>Şase & airbag hatasız</b></span></div>
  <div class="inf"><i>i</i><span><b>Sağ arka çamurluk</b>Lokal boyalı</span></div>
  <div class="inf"><i>i</i><span><b>Kaput ön taraf</b>Ufak boyasız düzeltme</span></div>
  <div class="inf"><i>i</i><span><b>TRAMER</b>2 adet, bedelsiz</span></div>
</div>'''))
# 8 price + contact
S.append(("V8",bg('cl_hero.jpg',.3,14)+f'''
{eb('8/8')}
<div class="ttl" style="top:220px;font-size:64px;font-style:normal;font-weight:600">Fiyat</div>
<div class="ttl" style="top:300px;font-size:140px;white-space:nowrap">1.180.000 TL</div>
<div class="desc" style="top:480px;font-weight:600">Katılım bankaları aracılığıyla uygun kredi imkânı</div>
<div class="contact2"><div><small>WhatsApp</small><b>+90 555 575 50 80</b></div><div><small>Adres</small><b>Başakşehir · İstanbul</b></div><div><small>Sahibinden</small><b>Cartopia Başakşehir</b></div></div>'''))

src=open('row2.html').read().split('</style>')[0]
extra=f'''
.frame{{position:absolute;object-fit:cover;border-radius:36px;border:12px solid rgba(255,255,255,.95);box-shadow:0 30px 70px rgba(10,20,48,.4);z-index:3}}
.tagb{{position:absolute;z-index:5;padding:14px 28px;border-radius:999px;background:#fff;color:#1A3060;font-size:32px;font-weight:800}}
.card2{{position:absolute;left:84px;right:84px;top:330px;background:rgba(255,255,255,.96);border-radius:40px;padding:16px 48px;color:{NAVY};box-shadow:0 30px 70px rgba(10,20,48,.35)}}
.card2 .row{{display:flex;justify-content:space-between;padding:26px 0;border-bottom:2px solid #E3EBF8;font-size:36px}}
.card2 .row:last-child{{border-bottom:0}}
.card2 .row span{{color:#596173;font-weight:500}}
.card2 .row b{{font-weight:800}}
.eqg{{position:absolute;left:84px;right:84px;top:340px;display:grid;grid-template-columns:1fr 1fr;gap:20px}}
.eqg div{{display:flex;align-items:center;gap:18px;background:rgba(255,255,255,.95);color:{NAVY};border-radius:28px;padding:30px 26px;font-size:32px;font-weight:700;box-shadow:0 16px 40px rgba(10,20,48,.25)}}
.eqg i{{flex:none;width:52px;height:52px;border-radius:50%;background:linear-gradient(135deg,{BRIGHT},{BLUE});color:#fff;display:grid;place-items:center;font-style:normal;font-size:28px}}
.exp{{position:absolute;left:84px;right:84px;top:390px;display:flex;flex-direction:column;gap:18px}}
.exp div{{display:flex;align-items:center;gap:22px;border-radius:28px;padding:24px 30px;box-shadow:0 16px 40px rgba(10,20,48,.25)}}
.exp .ok{{background:#fff;color:{NAVY}}}
.exp .inf{{background:rgba(14,30,68,.88);color:#fff}}
.exp i{{flex:none;width:58px;height:58px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:32px;font-weight:900}}
.exp .ok i{{background:{BLUE};color:#fff}}
.exp .inf i{{background:#fff;color:{NAVY};font-style:italic}}
.exp span{{font-size:30px;display:flex;flex-direction:column}}
.exp b{{font-size:36px;font-weight:800}}
.contact2{{position:absolute;left:84px;right:84px;top:620px;display:flex;flex-direction:column;gap:22px}}
.contact2 div{{background:rgba(255,255,255,.96);color:{NAVY};border-radius:28px;padding:24px 36px;display:flex;flex-direction:column}}
.contact2 small{{font-size:24px;color:#596173;font-weight:500}}
.contact2 b{{font-size:42px;font-weight:800}}
'''
out=[src+extra+'</style></head><body>\n<svg width="0" height="0" style="position:absolute"><symbol id="sp" viewBox="0 0 24 24"><path d="M12 0C12.9 6.6 17.4 11.1 24 12 17.4 12.9 12.9 17.4 12 24 11.1 17.4 6.6 12.9 0 12 6.6 11.1 11.1 6.6 12 0Z" fill="currentColor"/></symbol></svg>']
for sid,body in S:
    out.append(f'<div class="post C" data-id="{sid}">{body}<div class="line"><svg style="color:#fff"><use href="#sp"/></svg></div><img class="logo" src="logo_white.png"></div>')
out.append('</body></html>')
open('clio.html','w').write("\n".join(out)); print(len(S))
