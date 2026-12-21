# SATILDI şablonu (معتمد)

التصميم المعتمد لبوستات "Satıldı" (تم البيع). أول مرة استعملناه كان مع 2021 Dacia Duster (`instagram/aralik/Satildi_Dacia_Duster/`):
- **الدرجة:** الفاتح (العمود النص)، يعني الخلفية زرقا متدرجة والكتابة بيضا، والخلفية صورة مصافحة مضبّبة.
- **الصورة:** صورة السيارة من قدام بزاوية 3/4، بإطار أبيض، والسيارة لازم تبين كلها وما في شي فوقها.
- **الختم:** مستطيل بأصفر صاحبندان (#FFE800)، الكتابة سودا، وعليه إطار أسود رفيع، ومايل -6°:
  - CARTOPIA · BAŞAKŞEHİR
  - **SATILDI**
  - شريط أسود فيه "✓ Teslim edildi" وجنبه السنة
- **النص:** "Yeni sahibine / hayırlı olsun!"، وكرت "Aracınızı satmak mı istiyorsunuz?" مع زر "DM'den yazın".
- **بيطلع:** بوست 4:5 وستوري 9:16 مع بعض.

## التشغيل
```
python3 instagram/sablonlar/satildi/satildi.py --photo <صورة_السيارة.jpg> --car "2021 DACIA DUSTER" --out instagram/<الشهر>/Satildi_<Marka_Model>
```
- `--pos "50% 46%"` لتزبيط الكادر إذا لزم.
- `--year 2026` سنة البيع.

## الكابشن (بتتغير بس بيانات السيارة)
```
SATILDI! ✅🔑

<YIL> <MARKA MODEL MOTOR VİTES> yeni sahibine kavuştu.
Yeni sahibine hayırlı olsun, nice güzel kilometrelere! 🚗💙

Aracınızı satmak mı istiyorsunuz? Ekspertizli, şeffaf ve hızlı süreç için bize yazın.
Sıradaki satış sizin aracınız olsun!

━━━━━━━━━━
Cartopia | Hızlı Satış, Garantili Alış!
📍 Başakşehir, İstanbul
💬 WhatsApp: +90 555 575 50 80
🚗 Sahibinden'de bizi arayın: "Cartopia Başakşehir"

#cartopia #satıldı #<markamodel> #ikincielaraba #istanbul
```
