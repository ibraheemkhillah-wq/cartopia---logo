NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'
SP='<svg class="sp"><use href="#sp"/></svg>'
def eb(c): return f'<div class="eyebrow" style="color:{BLUE}">{SP}<span style="color:{NAVY}">ARABA SÖZLÜĞÜ</span></div><div class="count" style="color:{NAVY}">{c}</div>'
def bg(img,op=.32,bl=8,pos='50% 50%'):
    return f'<div class="bgS"></div><img src="{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};opacity:{op};filter:blur({bl}px) saturate(.55) brightness(1.45);transform:scale(1.06)">'
S=[]
# 1 cover – clear photo in the middle, gradient around
S.append(("T1",f'''<div class="bgS"></div>
<img src="d_phone.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.35;filter:blur(14px) saturate(.55) brightness(1.45);transform:scale(1.08)">
<img class="fadeimg" src="d_phone.jpg" style="top:440px;height:820px;object-position:45% 45%">
<div class="ghostN" style="right:30px;top:60px;font-size:360px">T</div>
{eb('KAYDIR →')}
<h1 class="nv" style="top:170px;font-size:110px">TRAMER<br><span style="color:{BLUE}">kaydı nedir?</span></h1>
<div class="chips" style="bottom:200px"><span class="pill wt">Kaydet, işine yarayacak</span></div>'''))
# 2 definition – acronym breakdown
rows=[("TRA","Trafik"),("M","Sigortaları"),("ER","Bilgi Merkezi")]
S.append(("T2",bg('k_listings.jpg')+f'''
{eb('2/6')}
<h1 class="nv" style="top:170px;font-size:92px">TRAMER =</h1>
<div style="position:absolute;left:84px;right:84px;top:340px;display:flex;flex-direction:column;gap:22px">
  <div class="defrow"><b>Sigorta</b><span>Şirketlerinin ortak veri merkezi</span></div>
  <div class="defrow"><b>Hasar</b><span>Kaza sonrası yapılan ödemeler kaydedilir</span></div>
  <div class="defrow"><b>Plaka</b><span>Kayıt araca bağlıdır, sahibi değişse de kalır</span></div>
</div>
<p class="dsc" style="top:1010px">Kısacası TRAMER, aracın <b>sigortadan ödenmiş hasar geçmişidir</b>.</p>'''))
# 3 what it shows – report card
S.append(("T3",bg('d_report.jpg',.30,6)+f'''
{eb('3/6')}
<h1 class="nv" style="top:170px;font-size:92px">Kayıtta neler<br><span style="color:{BLUE}">görünür?</span></h1>
<div class="tcard" style="top:450px">
  <div class="thead">{SP}<span>Hasar Kaydı</span><small>Örnek görsel</small></div>
  <div class="trow"><span>Hasar tarihi</span><b>12.03.2023</b></div>
  <div class="trow"><span>Hasar tutarı</span><b>18.400 TL</b></div>
  <div class="trow"><span>Hasar türü</span><b>Maddi hasar</b></div>
  <div class="trow"><span>Kayıt sayısı</span><b>1</b></div>
</div>'''))
# 4 how to query – phone SMS
S.append(("T4",bg('d_phone.jpg',.30,8,'40% 50%')+f'''
{eb('4/6')}
<h1 class="nv" style="top:170px;font-size:88px;width:520px">Nasıl<br>sorgulanır?</h1>
<div class="steps2">
  <div><i>1</i><span><b class="h">SMS ile</b>"TRAMER boşluk plaka" yazıp <b>5664</b>'e gönderin</span></div>
  <div><i>2</i><span><b class="h">e-Devlet</b>"Araç hasar kaydı sorgulama"</span></div>
</div>
<div class="phone2"><div class="scr2">
  <div class="msg2 me">TRAMER 34ABC123</div>
  <div class="to2">Alıcı: 5664</div>
  <div class="msg2 in">Aracınıza ait hasar kayıtları…</div>
  <small>Örnek görsel</small>
</div></div>'''))
# 5 record = bad car? – comparison
S.append(("T5",bg('c_passat.jpg',.30,10)+f'''
{eb('5/6')}
<h1 class="nv" style="top:170px;font-size:84px">Kayıt var =<br><span style="color:{BLUE}">kötü araç mı?</span></h1>
<p class="dsc" style="top:400px">Her zaman değil. Önemli olan <b>tutar</b> ve <b>hangi parça</b> olduğu.</p>
<div class="cmp3">
  <div class="ok"><em>Küçük kayıt</em><b>3.500 TL</b><span>Ayna, tampon çizik</span></div>
  <div class="bad"><em>Büyük kayıt</em><b>250.000 TL</b><span>Şasi, airbag, ağır hasar</span></div>
</div>
<p class="dsc" style="top:1010px;font-size:30px">Kayıt varsa mutlaka ekspertiz yaptırın. <span style="opacity:.6">(Örnek tutarlar)</span></p>'''))
# 6 CTA
S.append(("T6",f'''<div class="bgS"></div>
<img src="d_showroom.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:40% 50%;opacity:.5;filter:saturate(.6) brightness(1.35)">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(236,243,255,.95) 0%,rgba(236,243,255,.75) 50%,rgba(236,243,255,.3) 80%,rgba(236,243,255,.9) 100%)"></div>
{eb('6/6')}
<h1 class="nv" style="top:220px;font-size:84px">Cartopia'da<br><span style="color:{BLUE}">TRAMER bilgisi<br>her zaman açık.</span></h1>
<p class="dsc" style="top:520px">Her aracımızın hasar kaydını satıştan önce sizinle paylaşıyoruz.</p>
<div class="chips" style="top:680px;bottom:auto"><span class="pill dk">Kaydet</span><span class="pill wt">Paylaş</span><span class="pill wt">DM'den sor</span></div>'''))

src=open('row2.html').read().split('</style>')[0]
extra=f'''
.defrow{{display:flex;align-items:center;gap:26px;background:#fff;border-radius:30px;padding:30px 34px;box-shadow:0 18px 44px rgba(14,30,68,.14)}}
.defrow b{{flex:none;width:200px;font-size:44px;font-weight:900;font-style:italic;color:{BLUE}}}
.defrow span{{font-size:32px;font-weight:600;color:{NAVY};line-height:1.3}}
.dsc b{{color:{NAVY}}}
.tcard{{position:absolute;left:110px;right:110px;top:470px;background:#fff;border-radius:40px;padding:34px 46px;color:{NAVY};box-shadow:0 30px 70px rgba(14,30,68,.25)}}
.thead{{display:flex;align-items:center;gap:14px;font-size:38px;font-weight:800;padding-bottom:20px;border-bottom:3px solid #E3EBF8;color:{BLUE}}}
.thead span{{color:{NAVY}}}
.thead small{{margin-left:auto;font-size:22px;font-weight:500;color:#8A93A6}}
.trow{{display:flex;justify-content:space-between;padding:24px 0;border-bottom:2px solid #EEF2FA;font-size:34px}}
.trow:last-child{{border-bottom:0}}
.trow span{{color:#596173}}
.trow b{{color:{NAVY}}}
.steps2{{position:absolute;left:84px;top:450px;width:520px;display:flex;flex-direction:column;gap:26px}}
.steps2 div{{display:flex;gap:20px;align-items:flex-start;background:#fff;border-radius:28px;padding:26px;box-shadow:0 16px 40px rgba(14,30,68,.14)}}
.steps2 i{{flex:none;width:64px;height:64px;border-radius:50%;background:linear-gradient(135deg,{BRIGHT},{BLUE});color:#fff;display:grid;place-items:center;font-style:italic;font-weight:900;font-size:34px}}
.steps2 span{{font-size:28px;color:#2A3A5E;line-height:1.35}}
.steps2 b{{color:{NAVY};font-weight:800}}
.steps2 b.h{{display:block;font-size:34px}}
.phone2{{position:absolute;right:70px;top:300px;width:360px;height:740px;border-radius:56px;background:#0B1020;padding:16px;transform:rotate(5deg);box-shadow:0 40px 80px rgba(14,30,68,.4)}}
.scr2{{width:100%;height:100%;border-radius:42px;background:#F3F7FF;padding:80px 24px 24px;display:flex;flex-direction:column;gap:18px}}
.msg2{{border-radius:24px;padding:18px 22px;font-size:24px;font-weight:600;max-width:90%}}
.msg2.me{{align-self:flex-end;background:{BRIGHT};color:#fff}}
.msg2.in{{align-self:flex-start;background:#fff;color:{NAVY};box-shadow:0 6px 16px rgba(14,30,68,.1)}}
.to2{{align-self:flex-end;font-size:18px;color:#8A93A6}}
.scr2 small{{margin-top:auto;text-align:center;font-size:16px;color:#8A93A6}}
.cmp3{{position:absolute;left:84px;right:84px;top:540px;display:grid;grid-template-columns:1fr 1fr;gap:24px}}
.cmp3 div{{border-radius:36px;padding:36px 30px;display:flex;flex-direction:column;gap:10px;box-shadow:0 20px 50px rgba(14,30,68,.16)}}
.cmp3 .ok{{background:#fff;color:{NAVY}}}
.cmp3 .bad{{background:{NAVY};color:#fff}}
.cmp3 em{{font-style:normal;font-size:28px;font-weight:700;opacity:.8}}
.cmp3 b{{font-size:64px;font-weight:900;font-style:italic}}
.cmp3 .ok b{{color:{BLUE}}}
.cmp3 span{{font-size:28px;opacity:.85}}
'''
out=[src+extra+'</style></head><body>\n<svg width="0" height="0" style="position:absolute"><symbol id="sp" viewBox="0 0 24 24"><path d="M12 0C12.9 6.6 17.4 11.1 24 12 17.4 12.9 12.9 17.4 12 24 11.1 17.4 6.6 12.9 0 12 6.6 11.1 11.1 6.6 12 0Z" fill="currentColor"/></symbol></svg>']
for sid,body in S:
    out.append(f'<div class="post S" data-id="{sid}">{body}<div class="line"><svg style="color:{NAVY}"><use href="#sp"/></svg></div><img class="logo" src="logo_navy.png"></div>')
out.append('</body></html>')
open('tramer.html','w').write("\n".join(out))
print(len(S))
