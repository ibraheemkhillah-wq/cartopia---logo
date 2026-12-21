NAVY='#0E1E44'; BLUE='#3E6AB3'; BRIGHT='#568DF0'; RED='#E5484D'
import sys
V=sys.argv[1] if len(sys.argv)>1 else 'green'
FILL,INK,RING={'green':('#1FA85A','#FFFFFF','rgba(255,255,255,.85)'),'yellow':('#FFC928','#0E1E44','rgba(14,30,68,.75)')}[V]
SP='<svg class="sp"><use href="#sp"/></svg>'
body=f'''<div class="bgC"></div>
<img src="d_handshake.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.28;filter:blur(14px);transform:scale(1.08)">
<div class="eyebrow">{SP}<span>SATILANLAR</span></div><div class="count">2021 DACIA DUSTER</div>
<div class="ph"><img src="du_34r.jpg"><div class="phg"></div></div>
<div class="sq"><small>CARTOPIA · BAŞAKŞEHİR</small><b>SATILDI</b><div class="row"><em>✓ Teslim edildi</em><i>2026</i></div></div>
<div class="h1a">Yeni sahibine</div>
<div class="h1b">hayırlı<br>olsun!</div>

<div class="cta"><div><b>Aracınızı satmak mı istiyorsunuz?</b><span>Hızlı Satış, Garantili Alış!</span></div><em>DM'den yazın</em></div>'''
src=open('row2.html').read().split('</style>')[0]
extra=f'''
.post .eyebrow,.post .count{{top:240px}}
.post .line{{bottom:330px}}
.post .logo{{bottom:236px;height:70px}}
.sq{{position:absolute;left:570px;top:1075px;width:426px;height:226px;background:#FFE800;border-radius:26px;transform:rotate(-6deg);box-shadow:0 20px 40px rgba(8,20,52,.4);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;z-index:6;color:#1C1C1C;outline:4px solid #1C1C1C;outline-offset:-14px}}
.sq small{{font:800 15px Poppins;letter-spacing:2.5px}}
.sq b{{font:900 92px/1 Poppins;letter-spacing:-1px}}
.sq em{{font-style:normal;background:#1C1C1C;color:#FFE800;font:800 22px Poppins;padding:8px 18px;border-radius:12px}}
.sq .row{{display:flex;align-items:center;gap:16px}}
.sq i{{font-style:normal;font:700 18px Poppins;letter-spacing:6px;opacity:.75}}
.ph{{position:absolute;left:84px;top:330px;width:912px;height:680px;border-radius:44px;overflow:hidden;box-shadow:0 30px 70px rgba(8,20,52,.45);outline:6px solid rgba(255,255,255,.9)}}
.ph img{{width:100%;height:100%;object-fit:cover;object-position:50% 46%;filter:saturate(.85)}}
.phg{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,30,68,0) 55%,rgba(14,30,68,.45))}}
.tag{{position:absolute;right:26px;top:26px;background:rgba(255,255,255,.95);color:{NAVY};font:800 26px Poppins;padding:12px 24px;border-radius:999px;display:flex;align-items:center;gap:10px}}
.tag:before{{content:"";width:14px;height:14px;border-radius:50%;background:#2DBE6C}}
.h1a{{position:absolute;left:84px;top:1065px;font:700 50px/1 Poppins;color:#fff;opacity:.92}}
.h1b{{position:absolute;left:78px;top:1120px;font:italic 900 104px/.98 Poppins;color:#fff;letter-spacing:-2px}}
.spec{{position:absolute;left:84px;top:1060px;font:600 0px Poppins}}
.chips2{{position:absolute;left:84px;top:988px;display:flex;gap:12px}}
.chips2 span{{border:2px solid rgba(255,255,255,.7);color:#fff;font:600 26px Poppins;padding:8px 20px;border-radius:999px}}
.cta{{position:absolute;left:84px;right:84px;top:1390px;background:#fff;border-radius:28px;padding:18px 18px 18px 32px;display:flex;align-items:center;justify-content:space-between;box-shadow:0 18px 44px rgba(8,20,52,.3)}}
.cta b{{display:block;font:800 30px Poppins;color:{NAVY}}}
.cta span{{display:block;font:italic 700 24px Poppins;color:{BLUE}}}
.cta em{{font-style:normal;background:linear-gradient(135deg,{BRIGHT},{BLUE});color:#fff;font:800 28px Poppins;padding:20px 30px;border-radius:20px;white-space:nowrap}}
'''
defs='''<svg width="0" height="0" style="position:absolute"><symbol id="sp" viewBox="0 0 24 24"><path d="M12 0C12.9 6.6 17.4 11.1 24 12 17.4 12.9 12.9 17.4 12 24 11.1 17.4 6.6 12.9 0 12 6.6 11.1 11.1 6.6 12 0Z" fill="currentColor"/></symbol>
<filter id="grunge" x="-20%" y="-30%" width="140%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -1.7 0 0 0 1.85" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter></svg>'''
out=[src+extra+'</style></head><body>\n'+defs]
out.append(f'<div class="post C" data-id="SOLDS" style="height:1920px">{body}<div class="line"><svg><use href="#sp"/></svg></div><img class="logo" src="logo_white.png"></div>')
out.append('</body></html>')
open('sold_rect_story.html','w').write("\n".join(out))
