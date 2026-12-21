#!/usr/bin/env python3
"""Cartopia · SATILDI şablonu (onaylı tasarım: açık ton + Sahibinden sarısı dikdörtgen mühür).

Kullanım:
  python3 satildi.py --photo /yol/arac.jpg --car "2021 DACIA DUSTER" --out /yol/klasor/Satildi_Dacia_Duster \
                     [--pos "50% 46%"] [--year 2026]

Çıktı: <out>/<isim>.jpg (post 4:5) ve <out>/<isim>_Story.jpg (story 9:16), 2160 px genişlik.
Fotoğraf: aracın önden 3/4 fotoğrafı (arkadan/yandan değil). Araç tamamen görünür kalmalı;
mühür fotoğrafın üstüne binmez. --pos ile kadrajı ayarla (object-position).
"""
import argparse, os, shutil, subprocess, tempfile
from PIL import Image

NAVY = '#0E1E44'; BLUE = '#3E6AB3'; BRIGHT = '#568DF0'
HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, 'assets')
SPDEF = ('<svg width="0" height="0" style="position:absolute"><symbol id="sp" viewBox="0 0 24 24">'
         '<path d="M12 0C12.9 6.6 17.4 11.1 24 12 17.4 12.9 12.9 17.4 12 24 11.1 17.4 6.6 12.9 0 12 6.6 11.1 11.1 6.6 12 0Z" '
         'fill="currentColor"/></symbol></svg>')

# layout: (photo_top, photo_h, h1a, h1b, stamp_top, cta_top)
POST  = dict(h=1350, ph=(175, 560), h1a=790,  h1b=845,  sq=800,  cta=1058, story=False)
STORY = dict(h=1920, ph=(330, 680), h1a=1065, h1b=1120, sq=1075, cta=1390, story=True)


def css(L, pos):
    s = f'''
.sq{{position:absolute;left:570px;top:{L['sq']}px;width:426px;height:226px;background:#FFE800;border-radius:26px;transform:rotate(-6deg);box-shadow:0 20px 40px rgba(8,20,52,.4);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;z-index:6;color:#1C1C1C;outline:4px solid #1C1C1C;outline-offset:-14px}}
.sq small{{font:800 15px Poppins;letter-spacing:2.5px}}
.sq b{{font:900 92px/1 Poppins;letter-spacing:-1px}}
.sq em{{font-style:normal;background:#1C1C1C;color:#FFE800;font:800 22px Poppins;padding:8px 18px;border-radius:12px}}
.sq .row{{display:flex;align-items:center;gap:16px}}
.sq i{{font-style:normal;font:700 18px Poppins;letter-spacing:6px;opacity:.75}}
.ph{{position:absolute;left:84px;top:{L['ph'][0]}px;width:912px;height:{L['ph'][1]}px;border-radius:44px;overflow:hidden;box-shadow:0 30px 70px rgba(8,20,52,.45);outline:6px solid rgba(255,255,255,.9)}}
.ph img{{width:100%;height:100%;object-fit:cover;object-position:{pos};filter:saturate(.85)}}
.phg{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,30,68,0) 55%,rgba(14,30,68,.45))}}
.h1a{{position:absolute;left:84px;top:{L['h1a']}px;font:700 50px/1 Poppins;color:#fff;opacity:.92}}
.h1b{{position:absolute;left:78px;top:{L['h1b']}px;font:italic 900 104px/.98 Poppins;color:#fff;letter-spacing:-2px}}
.cta{{position:absolute;left:84px;right:84px;top:{L['cta']}px;background:#fff;border-radius:28px;padding:18px 18px 18px 32px;display:flex;align-items:center;justify-content:space-between;box-shadow:0 18px 44px rgba(8,20,52,.3)}}
.cta b{{display:block;font:800 30px Poppins;color:{NAVY}}}
.cta span{{display:block;font:italic 700 24px Poppins;color:{BLUE}}}
.cta em{{font-style:normal;background:linear-gradient(135deg,{BRIGHT},{BLUE});color:#fff;font:800 28px Poppins;padding:20px 30px;border-radius:20px;white-space:nowrap}}
'''
    if L['story']:
        s += '''.post .eyebrow,.post .count{top:240px}
.post .line{bottom:330px}
.post .logo{bottom:236px;height:70px}
'''
    return s


def page(L, car, year, pos):
    SP = '<svg class="sp"><use href="#sp"/></svg>'
    body = f'''<div class="bgC"></div>
<img src="d_handshake.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.28;filter:blur(14px);transform:scale(1.08)">
<div class="eyebrow">{SP}<span>SATILANLAR</span></div><div class="count">{car.upper()}</div>
<div class="ph"><img src="car.jpg"><div class="phg"></div></div>
<div class="sq"><small>CARTOPIA · BAŞAKŞEHİR</small><b>SATILDI</b><div class="row"><em>✓ Teslim edildi</em><i>{year}</i></div></div>
<div class="h1a">Yeni sahibine</div>
<div class="h1b">hayırlı<br>olsun!</div>
<div class="cta"><div><b>Aracınızı satmak mı istiyorsunuz?</b><span>Hızlı Satış, Garantili Alış!</span></div><em>DM'den yazın</em></div>'''
    head = open(os.path.join(A, 'base_head.html'), encoding='utf-8').read()
    return (head + css(L, pos) + '</style></head><body>\n' + SPDEF +
            f'<div class="post C" style="height:{L["h"]}px">{body}'
            '<div class="line"><svg><use href="#sp"/></svg></div><img class="logo" src="logo_white.png"></div></body></html>')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--photo', required=True)
    ap.add_argument('--car', required=True, help='ör. "2021 DACIA DUSTER"')
    ap.add_argument('--out', required=True, help='çıktı klasörü')
    ap.add_argument('--name', help='dosya adı (varsayılan: klasör adı)')
    ap.add_argument('--pos', default='50% 46%', help='fotoğraf kadrajı (object-position)')
    ap.add_argument('--year', default='2026')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    name = a.name or os.path.basename(os.path.normpath(a.out))
    w = tempfile.mkdtemp(prefix='satildi_')
    for f in ('logo_white.png', 'd_handshake.jpg', 'renderhq.js'):
        shutil.copy(os.path.join(A, f), w)
    Image.open(a.photo).convert('RGB').save(os.path.join(w, 'car.jpg'), quality=95)
    for tag, L in (('', POST), ('_Story', STORY)):
        open(os.path.join(w, 'p.html'), 'w', encoding='utf-8').write(page(L, a.car, a.year, a.pos))
        subprocess.run(['node', 'renderhq.js', w, 'p.html', 'r', '.post', '1'], cwd=w, check=True)
        dst = os.path.join(a.out, f'{name}{tag}.jpg')
        Image.open(os.path.join(w, 'r_01.png')).convert('RGB').save(dst, quality=96, subsampling=0)
        print(dst)
    shutil.rmtree(w, ignore_errors=True)


if __name__ == '__main__':
    main()
