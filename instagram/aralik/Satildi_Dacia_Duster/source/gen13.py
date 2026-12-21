NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'; RED='#E5484D'
import sys
V=sys.argv[1] if len(sys.argv)>1 else 'green'
FILL,INK,RING={'green':('#1FA85A','#FFFFFF','rgba(255,255,255,.85)'),'yellow':('#FFC928','#0E1E44','rgba(14,30,68,.75)')}[V]
SP='<svg class="sp"><use href="#sp"/></svg>'
body=f'''<div class="bgC"></div>
<img src="d_handshake.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.28;filter:blur(14px);transform:scale(1.08)">
<div class="eyebrow">{SP}<span>SATILANLAR</span></div><div class="count">2021 DACIA DUSTER</div>
<div class="ph"><img src="du_34r.jpg"><div class="phg"></div><span class="tag">Yeni sahibine teslim edildi</span></div>
<div class="seal"><svg viewBox="0 0 320 320" width="320" height="320"><defs><path id="arc" d="M160,160 m-118,0 a118,118 0 1,1 236,0 a118,118 0 1,1 -236,0"/></defs>
<circle cx="160" cy="160" r="156" fill="{FILL}"/><circle cx="160" cy="160" r="146" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="160" cy="160" r="100" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/>
<text fill="{INK}" font-family="Poppins" font-weight="800" font-size="20" letter-spacing="0"><textPath href="#arc" textLength="728" lengthAdjust="spacing">CARTOPIA ★ BAŞAKŞEHİR ★ CARTOPIA ★ BAŞAKŞEHİR ★</textPath></text>
<text x="160" y="160" text-anchor="middle" fill="{INK}" font-family="Poppins" font-style="italic" font-weight="900" font-size="44">SATILDI</text>
<text x="160" y="196" text-anchor="middle" fill="{INK}" font-family="Poppins" font-weight="700" font-size="20" letter-spacing="5">★ 2026 ★</text></svg></div>
<div class="h1a">Yeni sahibine</div>
<div class="h1b">hayırlı<br>olsun!</div>

<div class="cta"><div><b>Aracınızı satmak mı istiyorsunuz?</b><span>Hızlı Satış, Garantili Alış!</span></div><em>DM'den yazın</em></div>'''
src=open('row2.html').read().split('</style>')[0]
extra=f'''
.ph{{position:absolute;left:84px;top:175px;width:912px;height:560px;border-radius:44px;overflow:hidden;box-shadow:0 30px 70px rgba(8,20,52,.45);outline:6px solid rgba(255,255,255,.9)}}
.ph img{{width:100%;height:100%;object-fit:cover;object-position:50% 46%;filter:saturate(.85)}}
.phg{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,30,68,0) 55%,rgba(14,30,68,.45))}}
.tag{{position:absolute;right:26px;top:26px;background:rgba(255,255,255,.95);color:{NAVY};font:800 26px Poppins;padding:12px 24px;border-radius:999px;display:flex;align-items:center;gap:10px}}
.tag:before{{content:"";width:14px;height:14px;border-radius:50%;background:#2DBE6C}}
.seal{{position:absolute;left:690px;top:745px;transform:rotate(-12deg);filter:url(#grunge) drop-shadow(0 14px 26px rgba(8,20,52,.35));z-index:6}}
.seal svg{{display:block}}
.h1a{{position:absolute;left:84px;top:790px;font:700 50px/1 Poppins;color:#fff;opacity:.92}}
.h1b{{position:absolute;left:78px;top:845px;font:italic 900 104px/.98 Poppins;color:#fff;letter-spacing:-2px}}
.spec{{position:absolute;left:84px;top:1060px;font:600 0px Poppins}}
.chips2{{position:absolute;left:84px;top:988px;display:flex;gap:12px}}
.chips2 span{{border:2px solid rgba(255,255,255,.7);color:#fff;font:600 26px Poppins;padding:8px 20px;border-radius:999px}}
.cta{{position:absolute;left:84px;right:84px;top:1058px;background:#fff;border-radius:28px;padding:18px 18px 18px 32px;display:flex;align-items:center;justify-content:space-between;box-shadow:0 18px 44px rgba(8,20,52,.3)}}
.cta b{{display:block;font:800 30px Poppins;color:{NAVY}}}
.cta span{{display:block;font:italic 700 24px Poppins;color:{BLUE}}}
.cta em{{font-style:normal;background:linear-gradient(135deg,{BRIGHT},{BLUE});color:#fff;font:800 28px Poppins;padding:20px 30px;border-radius:20px;white-space:nowrap}}
'''
defs='''<svg width="0" height="0" style="position:absolute"><symbol id="sp" viewBox="0 0 24 24"><path d="M12 0C12.9 6.6 17.4 11.1 24 12 17.4 12.9 12.9 17.4 12 24 11.1 17.4 6.6 12.9 0 12 6.6 11.1 11.1 6.6 12 0Z" fill="currentColor"/></symbol>
<filter id="grunge" x="-20%" y="-30%" width="140%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -1.7 0 0 0 1.85" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter></svg>'''
out=[src+extra+'</style></head><body>\n'+defs]
out.append(f'<div class="post C" data-id="SOLD">{body}<div class="line"><svg><use href="#sp"/></svg></div><img class="logo" src="logo_white.png"></div>')
out.append('</body></html>')
open(f'sold_{V}.html','w').write("\n".join(out))
