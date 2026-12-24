NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'; GRN='#22A55B'; ORG='#F5A623'; RED='#E5484D'
N=3
SP='<svg class="sp"><use href="#sp"/></svg>'
def eb(c): return f'<div class="eyebrow" style="color:{BLUE}">{SP}<span style="color:{NAVY}">ŞEFFAF RAPOR</span></div><div class="count" style="color:{NAVY}">{c}</div>'
def bg(img,op=.24,bl=10,pos='50% 50%'):
    return f'<div class="bgS"></div><img src="{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};opacity:{op};filter:blur({bl}px) saturate(.55) brightness(1.45);transform:scale(1.06)">'
def ic(p): return f'<svg viewBox="0 0 48 48" width="52" height="52" fill="none" stroke="{BLUE}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
ICONS=[
 '<rect x="4" y="9" width="16" height="30" rx="3"/><rect x="28" y="9" width="16" height="30" rx="3"/><path d="M21 24h6M23 21l-2 3 2 3M25 21l2 3-2 3"/>',
 '<path d="M4 32l6-8 6 8 6-8 6 8 6-8 6 8"/><path d="M30 8l3 6M38 10l-3 5M34 4v6"/>',
 '<path d="M24 5l15 9v18l-15 9-15-9V14z"/><circle cx="24" cy="23" r="6"/>',
 '<path d="M8 42C12 26 24 20 38 12"/><path d="M31 10l8 2-3 8"/><path d="M6 20h8M10 12h8"/>',
 '<rect x="9" y="5" width="30" height="38" rx="4"/><path d="M15 16h18M15 24h12M15 33l4 4 8-8"/>',
]
S=[]
# 1 cover
S.append(("S1",f'''<div class="bgS"></div>
<img src="sasi_cover.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 60%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(227,237,253,.97) 0%,rgba(227,237,253,.9) 24%,rgba(227,237,253,0) 44%,rgba(227,237,253,0) 78%,rgba(227,237,253,.92) 92%)"></div>
{eb('KAYDIR →')}
<h1 class="nv" style="top:170px;font-size:112px">Şasi hasarı<br><span style="color:{BLUE}">nasıl anlaşılır?</span></h1>
<div class="chips" style="bottom:200px"><span class="pill wt">Araç almadan önce mutlaka bakın</span></div>'''))
# 2 five signs - timeline
items=[('Panel aralıkları eşit değil','Kapı, kaput ve bagaj boşlukları sağda ve solda farklı.'),
 ('Kaynak ve mastik izi','Bağlantı noktalarında fabrika dışı kaynak, bozulmuş mastik.'),
 ('Cıvatalarda söküm izi','Çamurluk ve kapı cıvatalarında boya çatlağı, alet izi.'),
 ('Araç bir yana çekiyor','Ayara rağmen çekme, düzensiz lastik aşınması.'),
 ('Ekspertiz ve TRAMER','Raporda şasi notu, TRAMER\'de ağır hasar kaydı.')]
tl="".join(f'<div class="ti"><div class="tc">{ic(ICONS[i])}<i>{i+1}</i></div><div><b>{t}</b><span>{d}</span></div></div>' for i,(t,d) in enumerate(items))
S.append(("S2",bg('sasi_cover.jpg',.22,12)+f'''
{eb(f'2/{N}')}
<h1 class="nv" style="top:165px;font-size:76px">Dikkat edin:<br><span style="color:{BLUE}">5 işaret</span></h1>
<div class="tl">{tl}</div>'''))
# 3 report + sahibinden
rows=[('Şasi düzeltme','Yok'),('Şasi kesme / kaynak','Yok'),('Podyeler','Hatasız'),('Direkler (A · B · C)','Hatasız'),('Bagaj havuzu','Hatasız')]
rr="".join(f'<div class="rr"><span>{a}</span><em>✓ {b}</em></div>' for a,b in rows)
S.append(("S3",bg('d_report.jpg')+f'''
{eb(f'3/{N}')}
<h1 class="nv" style="top:165px;font-size:72px">Raporda<br><span style="color:{BLUE}">buraya bakın</span></h1>
<div class="rep"><div class="rh"><b>EKSPERTİZ RAPORU</b><span>Şasi &amp; Gövde</span><small>Örnek</small></div>{rr}
<p>Biri bile <b>"işlemli"</b> ise: fiyat da güvenlik de ciddi etkilenir.</p></div>
<div class="sbn2">
  <div class="sbt"><span>Tüm araçlarımız Sahibinden'de!</span><div class="sbm">sahibinden<span>.com</span></div></div>
  <div class="sbb"><small>Ekspertiz raporlarıyla birlikte inceleyin</small><b>Cartopia Başakşehir</b></div>
</div>'''))

src=open('row2.html').read().split('</style>')[0]
extra=f'''
.tl{{position:absolute;left:84px;right:84px;top:370px;display:flex;flex-direction:column;gap:20px}}
.tl:before{{content:"";position:absolute;left:52px;top:40px;bottom:40px;width:4px;border-radius:2px;background:linear-gradient({BRIGHT},{BLUE});opacity:.45}}
.ti{{position:relative;display:flex;align-items:center;gap:28px;background:rgba(255,255,255,.82);border-radius:30px;padding:16px 26px 16px 0;box-shadow:0 12px 30px rgba(14,30,68,.1);margin-left:0}}
.tc{{position:relative;flex:none;width:108px;height:108px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 10px 24px rgba(62,106,179,.25);margin-left:-2px}}
.tc i{{position:absolute;right:-6px;top:-6px;width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,{BRIGHT},{BLUE});color:#fff;font:italic 900 22px/40px Poppins;text-align:center}}
.ti b{{display:block;font:800 34px/1.15 Poppins;color:{NAVY}}}
.ti span{{display:block;font:500 25px/1.3 Poppins;color:#4A5875;margin-top:4px}}
.rep{{position:absolute;left:84px;right:84px;top:345px;background:#fff;border-radius:34px;padding:26px 34px 22px;box-shadow:0 20px 50px rgba(14,30,68,.16)}}
.rh{{display:flex;align-items:baseline;gap:16px;border-bottom:3px solid #E5ECF8;padding-bottom:14px;margin-bottom:6px}}
.rh b{{font:900 28px Poppins;letter-spacing:2px;color:{NAVY}}}
.rh span{{font:700 24px Poppins;color:{BLUE}}}
.rh small{{margin-left:auto;font:700 20px Poppins;color:#8A96AD;border:2px solid #C9D2E3;border-radius:10px;padding:2px 12px}}
.rr{{display:flex;align-items:center;justify-content:space-between;padding:11px 0;border-bottom:2px dashed #E5ECF8}}
.rr span{{font:600 28px Poppins;color:{NAVY}}}
.rr em{{font-style:normal;font:800 22px Poppins;color:#fff;background:{GRN};padding:6px 16px;border-radius:999px}}
.rep p{{margin-top:12px;font:500 24px/1.35 Poppins;color:#4A5875}}
.rep p b{{color:{RED};font-weight:800}}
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
    out.append(f'<div class="post S" data-id="{sid}">{body}<div class="line"><svg style="color:{NAVY}"><use href="#sp"/></svg></div><img class="logo" src="logo_navy.png"></div>')
out.append('</body></html>')
open('sasi.html','w').write("\n".join(out)); print(len(S))
