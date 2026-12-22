import re,json
A='/home/user/kayalux_offers/aromi/'; P=A+'pechatnitsa/'
src=open(A+'parfyumen-list-lux.html').read()
FF=''.join(re.findall(r'@font-face\{[^}]*\}',src)).replace('../site/','../../site/')
R=json.load(open(A+'aromati.json'))
G='linear-gradient(100deg,#9a7533 0%,#d9b766 25%,#f6e7b4 45%,#c49a48 65%,#ecd28d 85%,#9a7533 100%)'
G2='linear-gradient(135deg,#8a6629 0%,#d9b766 30%,#f6e7b4 48%,#c49a48 68%,#ecd28d 88%,#8a6629 100%)'
BASE='*{box-sizing:border-box;margin:0;padding:0}body{font-variant-numeric:lining-nums;-webkit-font-smoothing:antialiased}'
FIT='''<script>document.fonts.ready.then(()=>{document.querySelectorAll('[data-fit]').forEach(e=>{const W=e.parentElement.clientWidth-(+e.dataset.fit||0);let f=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>W&&f>3){f-=.1;e.style.fontSize=f+'px'}});document.body.dataset.ready=1})</script>'''
def orig(d,o,cls='o'):
  if d: return f'<span class="dz">{d}</span><i class="dm"></i><span class="pn">{o}</span>'
  return f'<span class="pn">{o}</span>'
# ---------- stickers A4 ----------
B=1.5; LW,LH=45,20; lx0,ly0,lpx,lpy=9,17,49,24
CW=12; CB=1.25; cpx=14.5; cx0=(210-(13*cpx-2.5))/2; cy0=238
cuts={'labels':[],'circles':[]}; h=''
for i,(n,k,d,o) in enumerate(R):
  c,r=i%4,i//4; x=lx0+c*lpx; y=ly0+r*lpy; cuts['labels'].append([x,y,LW,LH])
  dline=f'<div class="ld" data-fit>{d}</div>' if d else ''
  h+=f'''<div class="lb" style="left:{x-B}mm;top:{y-B}mm"><div class="fr"></div><div class="nc"><span>{n}</span></div>
<div class="tx"><div class="br">KAYA LUX</div><div class="k" data-fit>{k}</div><div class="rule"></div>{dline}<div class="lo" data-fit>{o}</div></div></div>'''
for i,(n,k,d,o) in enumerate(R):
  c,r=i%13,i//13; x=cx0+c*cpx; y=cy0+r*cpx; cuts['circles'].append([x+CW/2,y+CW/2,CW/2])
  h+=f'<div class="cc" style="left:{x-CB}mm;top:{y-CB}mm"><span>{n}</span></div>'
json.dump(cuts,open(P+'cuts.json','w'))
css=f'''{FF}{BASE}
.pg{{width:210mm;height:297mm;position:relative;background:#fff;overflow:hidden}}
.hd{{position:absolute;left:0;right:0;top:6mm;text-align:center;font-family:CG;font-size:8pt;color:#666}}
.sec{{position:absolute;left:9mm;font-family:CG;font-size:7pt;color:#888}}
.lb{{position:absolute;width:{LW+2*B}mm;height:{LH+2*B}mm;background:radial-gradient(ellipse at 25% 15%,#2b2114 0%,#120e09 55%,#070605 100%);overflow:hidden}}
.lb .fr{{position:absolute;inset:{B+1}mm;border:.2mm solid #c9a556;border-radius:1.3mm}}
.nc{{position:absolute;left:{B+2.2}mm;top:{B+(LH-12.6)/2}mm;width:12.6mm;height:12.6mm;border-radius:50%;background:{G2};padding:.5mm}}
.nc span,.cc span{{display:flex;width:100%;height:100%;border-radius:50%;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 35%,#2a2013,#060504 75%);box-shadow:inset 0 0 0 .3mm #060504,inset 0 0 0 .45mm #c9a556;font-family:CG;font-weight:700;line-height:1;color:#f0d690;letter-spacing:-.02em}}
.nc span{{font-size:16pt;padding-top:.5mm}}
.tx{{position:absolute;left:{B+16.2}mm;right:{B+2.2}mm;top:{B}mm;height:{LH}mm;display:flex;flex-direction:column;justify-content:center}}
.tx>div{{white-space:nowrap}}
.br{{font-family:CG;font-weight:600;font-size:4.8pt;letter-spacing:.38em;color:#b8954f;line-height:1.2}}
.k{{font-family:CG;font-weight:700;font-size:11pt;letter-spacing:.04em;line-height:1.05;color:#ecd28d;align-self:flex-start;max-width:100%}}
.rule{{width:9mm;height:.18mm;background:#b8954f;margin:.7mm 0 .6mm}}
.ld{{font-family:IN;font-weight:600;font-size:4.9pt;letter-spacing:.14em;text-transform:uppercase;color:#cdb27a;line-height:1.25;align-self:flex-start}}
.lo{{font-family:CG;font-weight:600;font-size:8.2pt;color:#fbf3e1;line-height:1.1;align-self:flex-start}}
.cc{{position:absolute;width:{CW+2*CB}mm;height:{CW+2*CB}mm;border-radius:50%;background:{G2};padding:{CB+.6}mm}}
.cc span{{font-size:15pt;padding-top:.5mm}}'''
html=f'''<!doctype html><html lang="bg"><head><meta charset="utf-8"><style>{css}</style></head><body><section class="pg">
<div class="hd">Kaya Lux · стикери за 35 мостри · етикети 45 × 20 мм (roll-on 5 мл) · кръгчета Ø 12 мм (капачки) · магента линия = рязане</div>
<div class="sec" style="top:12.5mm">Етикети за шишенцата</div><div class="sec" style="top:{cy0-5}mm">Кръгчета за капачките</div>
{h}</section>{FIT}</body></html>'''
open(P+'stikeri.html','w').write(html)
# ---------- list 176x136 ----------
def row(n,k,d,o):
  return f'<div class="r"><div class="im" style="background-image:url(../img/a{n:02d}.png)"></div><div class="nb">{n}</div><div class="k">{k}</div><div class="o"><div data-fit="12">{orig(d,o)}</div></div></div>'
c1=''.join(row(*x) for x in R[:18]); c2=''.join(row(*x) for x in R[18:])
lcss=f'''{FF}{BASE}
.pg{{width:176mm;height:136mm;position:relative;overflow:hidden;background:#070605;background-image:radial-gradient(ellipse at 50% -10%,#2a2114 0%,#0d0b08 50%,#050404 100%);color:#efe4c8}}
.fr{{position:absolute;inset:6mm;border:.35mm solid #c9a556;border-radius:.8mm}}.fr2{{position:absolute;inset:7mm;border:.12mm solid rgba(212,175,98,.55)}}
.g{{background:{G};-webkit-background-clip:text;background-clip:text;color:transparent}}
.hd{{position:absolute;left:0;right:0;top:8.6mm;text-align:center}}.hd img{{height:9mm;display:block;margin:0 auto}}
.sl{{font-family:CG;font-style:italic;font-weight:600;font-size:10.5pt;line-height:1.15;margin-top:.3mm;color:#e3c77e}}
.t{{font-family:CG;font-weight:700;font-size:7.6pt;letter-spacing:.45em;padding-left:.45em;margin-top:.3mm;color:#d9b766}}
.cols{{position:absolute;left:10mm;right:10mm;top:29.6mm;display:flex;gap:3mm}}.col{{flex:1;min-width:0}}
.r{{position:relative;display:flex;align-items:center;height:4.75mm;margin-bottom:.3mm;border:.16mm solid rgba(212,175,98,.8);border-radius:2.4mm;overflow:hidden;background:linear-gradient(90deg,#15110c,#0b0a08 60%)}}
.im{{position:absolute;right:-1mm;top:-1mm;bottom:-1mm;width:22mm;background-size:cover;background-position:center;filter:blur(.3mm) brightness(.5) saturate(.85);-webkit-mask-image:linear-gradient(90deg,transparent,rgba(0,0,0,.8));mask-image:linear-gradient(90deg,transparent,rgba(0,0,0,.8))}}
.nb{{position:relative;flex:none;width:6.6mm;height:3.7mm;margin-left:.55mm;border-radius:1.85mm;background:{G2};color:#1a1308;font-family:CG;font-weight:700;font-size:7.6pt;line-height:1;padding-top:.1mm;display:flex;align-items:center;justify-content:center}}
.k{{position:relative;flex:none;width:25.8mm;padding-left:1.6mm;font-family:CG;font-weight:700;font-size:7.5pt;letter-spacing:.035em;white-space:nowrap;color:#e6c879}}
.o{{position:relative;flex:1;min-width:0;padding-left:1.3mm;border-left:.15mm solid rgba(212,175,98,.6);height:2.8mm;display:flex;align-items:center}}
.o>div{{white-space:nowrap;display:flex;align-items:center;font-size:7.3pt}}
.dz{{font-family:IN;font-weight:600;font-size:.62em;letter-spacing:.1em;text-transform:uppercase;color:#cdb27a}}
.dm{{display:inline-block;width:.85mm;height:.85mm;background:#d4af62;transform:rotate(45deg);margin:0 1.1mm}}
.pn{{font-family:CG;font-weight:600;color:#fbf3e1;text-shadow:0 0 1mm #000}}
.ft{{position:absolute;bottom:7.7mm;left:0;right:0;text-align:center;font-family:CG}}
.ft .s{{font-style:italic;font-weight:600;font-size:8.4pt;color:#d9b766}}.ft .w{{font-weight:700;font-size:7pt;letter-spacing:.25em;color:#d4af62}}
.ft .d{{font-family:IN;font-size:3.8pt;color:#8d7f66;margin-top:.3mm}}'''
lhtml=f'''<!doctype html><html lang="bg"><head><meta charset="utf-8"><style>{lcss}</style></head><body><section class="pg"><div class="fr"></div><div class="fr2"></div>
<div class="hd"><img src="../logo-gold-noslogan.png"><div class="sl">Лукс, който се усеща</div><div class="t">ПАРФЮМЕН ЛИСТ</div></div>
<div class="cols"><div class="col">{c1}</div><div class="col">{c2}</div></div>
<div class="ft"><span class="s">Professional Scenting Solutions</span><span class="w">&nbsp; · &nbsp;www.kayalux.bg</span><div class="d">Ароматите Kaya Lux са собствени композиции, вдъхновени от посочените парфюми. Марките са собственост на техните притежатели.</div></div>
</section>{FIT}</body></html>'''
open(P+'list.html','w').write(lhtml)
# ---------- case sticker 134x99 ----------
kcss=f'''{FF}{BASE}
.pg{{width:134mm;height:99mm;position:relative;overflow:hidden;background:#070605;background-image:radial-gradient(ellipse at 50% 0%,#2a2114 0%,#0d0b08 55%,#050404 100%)}}
.f1{{position:absolute;inset:5.4mm;border:.5mm solid #c9a556;border-radius:6mm}}.f2{{position:absolute;inset:7.1mm;border:.18mm solid rgba(212,175,98,.6);border-radius:4.5mm}}
.c{{position:absolute;inset:2mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}.c img{{height:34mm}}
.sl{{font-family:CG;font-style:italic;font-weight:600;font-size:20pt;line-height:1.15;margin-top:1mm;color:#e3c77e}}
.orn{{display:flex;align-items:center;gap:2mm;margin:2.6mm auto 2.2mm;width:80mm}}.orn i{{flex:1;height:.3mm;background:{G}}}.orn b{{width:1.8mm;height:1.8mm;transform:rotate(45deg);background:#d4af62}}
.t{{font-family:CG;font-weight:700;font-size:11pt;letter-spacing:.42em;padding-left:.42em;color:#d9b766}}
.w{{font-family:CG;font-weight:700;font-size:9pt;letter-spacing:.3em;color:#c9a556;margin-top:1.8mm}}'''
khtml=f'''<!doctype html><html lang="bg"><head><meta charset="utf-8"><style>{kcss}</style></head><body><section class="pg"><div class="f1"></div><div class="f2"></div>
<div class="c"><img src="../logo-gold-noslogan.png"><div class="sl">Лукс, който се усеща</div><div class="orn"><i></i><b></b><i></i></div><div class="t">КОЛЕКЦИЯ АРОМАТИ</div><div class="w">www.kayalux.bg</div></div></section>{FIT}</body></html>'''
open(P+'stiker-kalaf.html','w').write(khtml)
print('built')
