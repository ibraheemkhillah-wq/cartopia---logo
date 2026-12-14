# Cartopia reels: shared parts

Every car reel from #03 on ends with the sahibinden store scene, then the end card.
Reels #01 (Bayon) and #02 (Arona) are published as they are and stay unchanged.

## sahibinden scene (`sahibinden.js`)
- About 2.4 s, right after the price reveal and before the end card.
- "Diğer araçlarımız için / bizi takip edin" → sahibinden.com badge → search box typing "cartopia" → result "Cartopia · Başakşehir · İstanbul" → "sahibinden'de "cartopia" yaz, tüm araçlarımızı gör".
- The badge is drawn in CSS (yellow #FFE800 with the "sahibinden.com" wordmark); swap in the official logo file if one is provided.
- Usage in a reel's HTML, before the end-card element:
  `<script src="../../_shared/sahibinden.js"></script>`, `<script>SHB.mount(document.getElementById('end'))</script>`,
  then `SHB.render(t, T0, 2.4)` inside `window.render`. Extend the music by one bar for the scene.

## End card (every car video: reels and stories)
The end card always carries three chips: `Başakşehir · İstanbul`, `DM · WhatsApp`, and a yellow
`sahibinden: Cartopia` chip on its own row (`.chip.y{background:#FFE800;border-color:#E6D100;color:#1C1C1C;font-weight:700}`,
`#cta` with `flex-wrap:wrap`).

## Caption block (add to every car caption, before the hashtags)
```
📍 Cartopia – Başakşehir / İstanbul
🔎 Bizi sahibinden'de bulabilirsiniz: "Cartopia"
🚘 Diğer araçlarımızı görmek için aramada "Cartopia" yazmanız yeterli
📩 Detaylar ve test sürüşü için DM veya WhatsApp
```
