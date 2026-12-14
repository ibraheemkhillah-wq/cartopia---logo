/* Cartopia standard closing scene: "find us on sahibinden".
   Light backgrounds (stories): SHB.mount(el, {light: true}).
   Include in a reel's HTML, before the end-card element:
     <script src="../../_shared/sahibinden.js"></script>
     <script>SHB.mount(document.getElementById('end'))</script>
   then call SHB.render(t, T0, D) from window.render (T0 = scene start, D = length in s, ~2.4).
   The scene is drawn over the reel; the end card follows at T0 + D. */
(function () {
  const css = `
#shb{position:absolute;inset:0;display:none}
#shbBg{position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 45%,#12285A 0%,#0A1734 45%,#03081A 100%)}
#shbK{position:absolute;left:0;right:0;top:560px;text-align:center;font-weight:600;font-size:44px;color:#BFD3FB}
#shbK b{display:block;font-weight:900;font-style:italic;font-size:92px;color:#fff;margin-top:6px}
#shbLogo{position:absolute;left:50%;top:820px;width:640px;height:170px;margin-left:-320px;border-radius:28px;background:#FFE800;display:flex;align-items:center;justify-content:center;box-shadow:0 30px 90px rgba(0,0,0,.5),0 0 80px rgba(255,232,0,.25)}
#shbLogo span{font-weight:800;font-size:84px;letter-spacing:-.02em;color:#1C1C1C}
#shbLogo span i{font-style:normal;font-weight:600;font-size:52px;color:#333}
#shbSearch{position:absolute;left:150px;right:150px;top:1050px;height:110px;border-radius:55px;background:#fff;display:flex;align-items:center;padding:0 40px;gap:24px;box-shadow:0 20px 60px rgba(0,0,0,.45)}
#shbSearch svg{width:46px;height:46px;flex:none}
#shbQ{font-weight:600;font-size:50px;color:#14264D;white-space:nowrap}
#shbCaret{display:inline-block;width:4px;height:52px;background:#2E5AA6;margin-left:4px;vertical-align:-8px}
#shbRes{position:absolute;left:150px;right:150px;top:1190px;height:130px;border-radius:30px;display:flex;align-items:center;gap:26px;padding:0 34px;background:linear-gradient(120deg,rgba(46,90,166,.45),rgba(12,26,60,.7));border:2px solid rgba(150,190,255,.45)}
#shbRes img{height:46px}
#shbRes .t{font-weight:600;font-size:30px;color:#BFD3FB;line-height:1.25}
#shbRes .t b{display:block;color:#fff;font-size:36px;font-weight:800}
#shbRes .go{margin-left:auto;width:64px;height:64px;border-radius:50%;background:linear-gradient(140deg,#8DB6FF,#2E5AA6);display:grid;place-items:center;font-weight:800;font-size:34px;color:#fff}
#shbSub{position:absolute;left:0;right:0;top:1380px;text-align:center;font-weight:600;font-size:34px;color:#DCE7FB}
#shbSub b{color:#FFE800;font-weight:700}
#shb.light #shbBg{background:radial-gradient(120% 70% at 50% 42%,#FFFFFF 0%,#EAF1FF 45%,#D3E2FF 100%)}
#shb.light #shbK{color:#3D5A92}#shb.light #shbK b{color:#0E1E44}
#shb.light #shbLogo{box-shadow:0 26px 60px rgba(14,30,68,.22)}
#shb.light #shbSearch{border:2px solid #C9D8F5;box-shadow:0 18px 44px rgba(14,30,68,.16)}
#shb.light #shbRes{background:linear-gradient(120deg,#1B3F86,#0E1E44);border-color:#2E5AA6;box-shadow:0 18px 44px rgba(14,30,68,.25)}
#shb.light #shbSub{color:#24365F}
#shb.light #shbSub b{color:#1C1C1C;background:#FFE800;padding:2px 12px;border-radius:8px}`;
  const html = `<div id="shbBg"></div>
    <div id="shbK">Diğer araçlarımız için<b>bizi takip edin</b></div>
    <div id="shbLogo"><span>sahibinden<i>.com</i></span></div>
    <div id="shbSearch"><svg viewBox="0 0 24 24" fill="none" stroke="#2E5AA6" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5.5 5.5"/></svg><span id="shbQ"></span><span id="shbCaret"></span></div>
    <div id="shbRes"><img src="logo_white.png" alt=""><div class="t"><b>Cartopia</b>Başakşehir · İstanbul</div><div class="go">›</div></div>
    <div id="shbSub"><b>sahibinden</b>'de “cartopia” yaz, tüm araçlarımızı gör</div>`;
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const pr = (t, a, b) => cl((t - a) / (b - a));
  const eo = x => 1 - Math.pow(1 - x, 4);
  const eio = x => x < .5 ? 8 * x ** 4 : 1 - Math.pow(-2 * x + 2, 4) / 2;
  const back = x => { const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  const S = (el, o) => { for (const k in o) el.style[k] = o[k]; };
  const $ = id => document.getElementById(id);
  window.SHB = {
    mount(before, opts = {}) {
      const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
      const d = document.createElement('div'); d.id = 'shb'; if (opts.light) d.className = 'light'; d.innerHTML = html;
      before.parentNode.insertBefore(d, before);
    },
    // timings are authored for D = 2.4 s and scaled to the given length
    render(t, T0, D = 2.4) {
      const on = t >= T0 && t < T0 + D + 0.05;
      $('shb').style.display = on ? 'block' : 'none';
      if (!on) return;
      const u = (t - T0) * 2.4 / D;            // scene-local time on the 2.4 s grid
      const out = eio(pr(u, 2.1, 2.4));
      const k = eo(pr(u, .05, .5));
      S($('shbK'), { opacity: k * (1 - out), transform: `translateY(${(1 - k) * 40 - out * 60}px)` });
      const lk = back(pr(u, .25, .65));
      S($('shbLogo'), { opacity: cl(lk * 1.5) * (1 - out), transform: `scale(${(.5 + .5 * cl(lk, 0, 1.1)) * (1 + .02 * Math.sin(t * 5))}) rotate(${(1 - cl(lk)) * -6}deg)` });
      const sk = eo(pr(u, .45, .8));
      S($('shbSearch'), { opacity: sk * (1 - out), transform: `translateY(${(1 - sk) * 50}px)` });
      const q = 'cartopia', nq = Math.floor(cl((u - .75) / .5) * q.length + 1e-6);
      $('shbQ').textContent = q.slice(0, nq);
      $('shbCaret').style.opacity = (Math.floor(t * 3) % 2 === 0 || (u > .7 && u < 1.3)) ? 1 : 0;
      const rk = back(pr(u, 1.35, 1.7));
      S($('shbRes'), { opacity: cl(rk) * (1 - out), transform: `translateY(${(1 - cl(rk, 0, 1.1)) * 40}px) scale(${.92 + .08 * cl(rk, 0, 1.05)})` });
      S($('shbSub'), { opacity: eo(pr(u, 1.55, 1.85)) * (1 - out) });
    }
  };
})();
