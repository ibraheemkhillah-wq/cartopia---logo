NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'
ORG='#F5A623'; PB='#3E7BEA'; RED='#E5484D'; GRY='#C9D2E3'
N=6
SP='<svg class="sp"><use href="#sp"/></svg>'
def eb(c): return f'<div class="eyebrow" style="color:{BLUE}">{SP}<span style="color:{NAVY}">ŞEFFAF RAPOR</span></div><div class="count" style="color:{NAVY}">{c}</div>'
def bg(img,op=.22,bl=10,pos='50% 50%'):
    return f'<div class="bgS"></div><img src="{img}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};opacity:{op};filter:blur({bl}px) saturate(.55) brightness(1.45);transform:scale(1.06)">'
# door panel svg: mode = orig / lokal / boya / degis
def door(mode,w=240):
    body={'orig':GRY,'lokal':GRY,'boya':PB,'degis':RED}[mode]
    patch=f'<ellipse cx="128" cy="150" rx="46" ry="34" fill="{ORG}"/><ellipse cx="128" cy="150" rx="60" ry="46" fill="none" stroke="{ORG}" stroke-width="4" stroke-dasharray="8 7"/>' if mode=='lokal' else ''
    return f'''<svg width="{w}" height="{int(w*1.05)}" viewBox="0 0 220 230"><path d="M20 90 L60 20 H200 V210 H20 Z" fill="{body}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/><path d="M42 86 L72 36 H184 V86 Z" fill="#fff" opacity=".85" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/>{patch}<rect x="150" y="112" width="34" height="10" rx="5" fill="{NAVY}"/></svg>'''
S=[]
# 1 cover
S.append(("L1",f'''<div class="bgS"></div>
<img src="lb_cover.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 60%;filter:saturate(.9) brightness(1.04)">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(227,237,253,.97) 0%,rgba(227,237,253,.9) 24%,rgba(227,237,253,0) 44%,rgba(227,237,253,0) 76%,rgba(227,237,253,.92) 92%)"></div>
<div style="position:absolute;left:740px;top:455px;width:240px;height:510px;border:5px dashed {ORG};border-radius:26px"></div>
<div style="position:absolute;left:700px;top:985px;background:{ORG};color:#fff;font:800 30px Poppins;padding:12px 26px;border-radius:40px;box-shadow:0 8px 24px rgba(0,0,0,.18)">Lokal boya alanı</div>
{eb('KAYDIR →')}
<h1 class="nv" style="top:170px;font-size:112px">Lokal boya<br><span style="color:{BLUE}">ne demek?</span></h1>
<div class="chips" style="bottom:200px"><span class="pill wt">İlanlarda en çok sorulan terim</span></div>'''))
# 2 definition + process
S.append(("L2",bg('cl_34l.jpg')+f'''
{eb(f'2/{N}')}
<h1 class="nv" style="top:170px;font-size:84px">Kısaca:</h1>
<div class="defbig">Parçanın <b>tamamı değil</b>, sadece <b>hasarlı küçük bölgesi</b> boyanır.</div>
<div class="flow">
  <div><i>1</i><b>Çizik / ufak iz</b><span>Kapı, çamurluk, tampon üzerinde</span></div>
  <div><i>2</i><b>Sadece o bölge</b><span>Zımparalanır, astarlanır</span></div>
  <div><i>3</i><b>Boya + pasta</b><span>Renk geçişi parçaya yedirilir</span></div>
</div>'''))
# 3 comparison with door icons
cards=[('orig','Orijinal','Fabrika boyası, işlem yok'),('lokal','Lokal boyalı','Sadece küçük bir bölge'),('boya','Boyalı','Parçanın tamamı boyanmış'),('degis','Değişen','Parça yenisiyle değişmiş')]
cc="".join(f'<div class="dc">{door(m,190)}<b>{t}</b><span>{d}</span></div>' for m,t,d in cards)
S.append(("L3",bg('du_front.jpg')+f'''
{eb(f'3/{N}')}
<h1 class="nv" style="top:170px;font-size:80px">Ekspertizde<br><span style="color:{BLUE}">renkler ne anlatır?</span></h1>
<div class="dgrid">{cc}</div>
<p class="dsc" style="top:1060px;font-size:27px">Renkler, Sahibinden ekspertiz şemasıyla aynı.</p>'''))
# 4 effect on value — ranking
rk=[('Orijinal',GRY,8,'Etki yok'),('Lokal boyalı',ORG,28,'Çok az etki'),('Boyalı',PB,55,'Orta etki'),('Değişen',RED,85,'En çok etki')]
rr="".join(f'<div class="rk"><div class="rl"><i style="background:{c}"></i><b>{t}</b><span>{d}</span></div><div class="rt"><em style="width:{w}%;background:{c}"></em></div></div>' for t,c,w,d in rk)
S.append(("L4",bg('c_passat.jpg',.22,10)+f'''
{eb(f'4/{N}')}
<h1 class="nv" style="top:170px;font-size:80px">Fiyata etkisi<br><span style="color:{BLUE}">ne kadar?</span></h1>
<div class="rank">{rr}</div>
<p class="dsc" style="top:1050px;font-size:29px"><b>Lokal boya</b>, ikinci el araçta en hafif işlemdir. Önemli olan <b>şase ve airbag</b>'in hatasız olması.</p>'''))
# 5 real examples from our cars
ex=[('cl_34l.jpg','45% 60%','2024 Renault Clio','Sağ arka çamurluk'),('op_34r.jpg','40% 62%','2022 Opel Corsa','Sağ arka çamurluk · sağ ön & orta iç direk'),('du_34r.jpg','55% 55%','2021 Dacia Duster','Sol ön kapı (sök-tak)')]
ee="".join(f'<div class="exr"><img src="{im}" style="object-position:{p}"><span><small>{t}</small><b>{d}</b></span><em>Lokal</em></div>' for im,p,t,d in ex)
S.append(("L5",bg('du_34l.jpg',.22,10)+f'''
{eb(f'5/{N}')}
<h1 class="nv" style="top:170px;font-size:80px">Bizim araçlarda<br><span style="color:{BLUE}">açıkça yazıyoruz</span></h1>
<div class="exl">{ee}</div>
<p class="dsc" style="top:1060px;font-size:28px">Hepsi ilanda ve ekspertiz raporunda belirtilmiştir.</p>'''))
# 6 CTA
S.append(("L6",f'''<div class="bgS"></div>
<img src="d_showroom.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:40% 50%;opacity:.5;filter:saturate(.6) brightness(1.35)">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(236,243,255,.95) 0%,rgba(236,243,255,.75) 50%,rgba(236,243,255,.3) 80%,rgba(236,243,255,.9) 100%)"></div>
{eb(f'{N}/{N}')}
<h1 class="nv" style="top:200px;font-size:84px">Cartopia'da<br><span style="color:{BLUE}">en küçük boya bile<br>ilanda yazılı.</span></h1>
<p class="dsc" style="top:540px">Araç almadan önce ekspertiz raporunu birlikte okuyalım.</p>
<div class="chips" style="top:670px;bottom:auto"><span class="pill dk">Kaydet</span><span class="pill wt">Paylaş</span><span class="pill wt">DM'den sor</span></div>
<div class="sbn2">
  <div class="sbt"><span>Tüm araçlarımız Sahibinden'de!</span><div class="sbm">sahibinden<span>.com</span></div></div>
  <div class="sbb"><small>Mağazamızı ziyaret edin</small><b>Cartopia Başakşehir</b><em>Aramaya "Cartopia" yazmanız yeterli</em></div>
</div>'''))

src=open('row2.html').read().split('</style>')[0]
extra=f'''
.dsc b{{color:{NAVY}}}
.sbn2{{position:absolute;left:84px;right:84px;top:790px;height:340px;border-radius:36px;background:#FFE800;color:#1C1C1C;padding:30px 40px;display:flex;flex-direction:column;justify-content:space-between;z-index:5;box-shadow:0 24px 60px rgba(14,30,68,.28)}}
.sbt{{display:flex;align-items:center;justify-content:space-between}}
.sbt>span{{font-size:30px;font-weight:800}}
.sbm{{background:#1C1C1C;color:#FFE800;font-size:34px;font-weight:800;padding:14px 24px;border-radius:16px}}
.sbm span{{font-weight:500;opacity:.85}}
.sbb{{display:flex;flex-direction:column}}
.sbb small{{font-size:26px;font-weight:600;opacity:.7}}
.sbb b{{font-size:64px;font-weight:900;font-style:italic;line-height:1.1}}
.sbb em{{font-style:normal;font-size:26px;font-weight:600;opacity:.75;margin-top:6px}}

.defbig{{position:absolute;left:84px;right:84px;top:300px;background:#fff;border-radius:36px;padding:40px 44px;font-size:44px;line-height:1.3;font-weight:600;color:{NAVY};box-shadow:0 20px 50px rgba(14,30,68,.16)}}
.defbig b{{color:{BLUE};font-weight:900;font-style:italic}}
.flow{{position:absolute;left:84px;right:84px;top:600px;display:flex;flex-direction:column;gap:20px}}
.flow div{{display:grid;grid-template-columns:72px 1fr;grid-template-rows:auto auto;column-gap:24px;align-items:center;background:rgba(255,255,255,.85);border-radius:28px;padding:22px 28px;box-shadow:0 12px 30px rgba(14,30,68,.1)}}
.flow i{{grid-row:1/3;width:72px;height:72px;border-radius:50%;background:linear-gradient(135deg,{BRIGHT},{BLUE});color:#fff;display:grid;place-items:center;font-style:italic;font-weight:900;font-size:36px}}
.flow b{{font-size:36px;font-weight:800;color:{NAVY}}}
.flow span{{font-size:28px;color:#4A5875}}
.dgrid{{position:absolute;left:84px;right:84px;top:400px;display:grid;grid-template-columns:1fr 1fr;gap:22px}}
.dc{{background:#fff;border-radius:32px;padding:20px 20px 24px;display:flex;flex-direction:column;align-items:center;text-align:center;box-shadow:0 16px 40px rgba(14,30,68,.14)}}
.dc svg{{height:170px;width:auto;margin-bottom:6px}}
.dc b{{font-size:36px;font-weight:900;font-style:italic;color:{NAVY}}}
.dc span{{font-size:24px;color:#596173}}
.rank{{position:absolute;left:84px;right:84px;top:390px;display:flex;flex-direction:column;gap:18px}}
.rk{{background:#fff;border-radius:28px;padding:20px 30px;box-shadow:0 14px 34px rgba(14,30,68,.12)}}
.rl{{display:flex;align-items:center;gap:16px;margin-bottom:14px}}
.rl i{{width:30px;height:30px;border-radius:8px;border:3px solid {NAVY}}}
.rl b{{font-size:36px;font-weight:800;color:{NAVY}}}
.rl span{{margin-left:auto;font-size:26px;color:#596173;font-weight:600}}
.rt{{height:16px;border-radius:8px;background:#E8EEF9}}
.rt em{{display:block;height:100%;border-radius:8px}}
.exl{{position:absolute;left:84px;right:84px;top:390px;display:flex;flex-direction:column;gap:22px}}
.exr{{display:flex;align-items:center;gap:26px;background:#fff;border-radius:32px;padding:18px;box-shadow:0 16px 40px rgba(14,30,68,.14)}}
.exr img{{flex:none;width:190px;height:150px;border-radius:24px;object-fit:cover}}
.exr span{{flex:1;display:flex;flex-direction:column;gap:6px}}
.exr small{{font-size:26px;color:#596173;font-weight:600}}
.exr b{{font-size:32px;font-weight:800;color:{NAVY};line-height:1.2}}
.exr em{{flex:none;font-style:normal;background:{ORG};color:#fff;font-weight:800;font-size:24px;padding:10px 18px;border-radius:999px;margin-right:10px}}
'''
out=[src+extra+'</style></head><body>\n<svg width="0" height="0" style="position:absolute"><symbol id="sp" viewBox="0 0 24 24"><path d="M12 0C12.9 6.6 17.4 11.1 24 12 17.4 12.9 12.9 17.4 12 24 11.1 17.4 6.6 12.9 0 12 6.6 11.1 11.1 6.6 12 0Z" fill="currentColor"/></symbol></svg>']
for sid,body in S:
    out.append(f'<div class="post S" data-id="{sid}">{body}<div class="line"><svg style="color:{NAVY}"><use href="#sp"/></svg></div><img class="logo" src="logo_navy.png"></div>')
out.append('</body></html>')
open('lokal.html','w').write("\n".join(out)); print(len(S))
