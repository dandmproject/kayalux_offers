import json
A='/home/user/kayalux_offers/aromi/'; P=A+'pechatnitsa/'
R=json.load(open(A+'aromati.json'))
LAT='U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
CYR='U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'
def ff(fam,file,style='normal'):
  return ''.join(f"@font-face{{font-family:{fam};src:url(../brand/{file}-{s}.woff2)format('woff2');font-weight:300 900;font-style:{style};unicode-range:{u}}}" for s,u in (('latin',LAT),('cyrillic',CYR)))
FF=ff('PF','playfair')+ff('PF','playfair-italic','italic')+ff('MR','manrope')
GOLD='#c9ab5f'; GOLDL='#e2c98a'
G2='linear-gradient(135deg,#8a6629 0%,#d9b766 30%,#f6e7b4 48%,#c49a48 68%,#ecd28d 88%,#8a6629 100%)'
BASE='*{box-sizing:border-box;margin:0;padding:0}body{font-variant-numeric:lining-nums;-webkit-font-smoothing:antialiased}'
FIT='''<script>document.fonts.ready.then(()=>{document.querySelectorAll('[data-fit]').forEach(e=>{const W=e.parentElement.clientWidth-(+e.dataset.fit||0);const ds=e.style.display;e.style.display='inline-block';let f=parseFloat(getComputedStyle(e).fontSize);while(e.scrollWidth>W&&f>3){f-=.1;e.style.fontSize=f+'px'}e.style.display=ds});document.body.dataset.ready=1})</script>'''
def orig(d,o):
  return (f'<span class="dz">{d}</span><i class="dm"></i>' if d else '')+f'<span class="pn">{o}</span>'
HEAD=lambda logo=10.5: f'''<div class="hd"><img src="../brand/logo-tight.png" style="height:{logo}mm"><div class="sl">Luxury you can feel</div><div class="t">PERFUME LIST</div></div>'''
HCSS=f'''.hd{{position:absolute;left:0;right:0;top:8mm;text-align:center}}.hd img{{display:block;margin:0 auto}}
.sl{{font-family:PF;font-weight:400;font-size:10pt;letter-spacing:.04em;color:{GOLD};margin-top:.9mm;line-height:1.1}}
.t{{display:flex;align-items:center;justify-content:center;gap:2.2mm;font-family:PF;font-weight:500;font-size:6.4pt;letter-spacing:.42em;color:{GOLD};margin-top:1mm}}
.t::before,.t::after{{content:"";width:16mm;height:.15mm;background:{GOLD}}}'''
PG=f'''.pg{{width:176mm;height:136mm;position:relative;overflow:hidden;background:#070605;background-image:radial-gradient(ellipse at 50% -10%,#2a2114 0%,#0d0b08 50%,#050404 100%);color:#efe4c8}}
.fr{{position:absolute;inset:6mm;border:.35mm solid {GOLD};border-radius:.8mm}}.fr2{{position:absolute;inset:7mm;border:.12mm solid rgba(201,171,95,.55)}}
.ft{{position:absolute;bottom:7.8mm;left:0;right:0;text-align:center;font-family:PF}}
.ft .s{{font-style:italic;font-size:7.6pt;color:{GOLD}}}.ft .w{{font-family:MR;font-weight:600;font-size:5.6pt;letter-spacing:.25em;color:{GOLD}}}
.ft .d{{font-family:PF;font-weight:400;font-size:4pt;color:#8d7f66;margin-top:.3mm}}
.dz{{font-family:MR;font-weight:700;font-size:.66em;letter-spacing:.1em;text-transform:uppercase;color:#cdb27a}}
.dm{{display:inline-block;width:.8mm;height:.8mm;background:{GOLD};transform:rotate(45deg);margin:0 1.1mm}}
.pn{{font-family:PF;font-weight:500;color:#fbf3e1}}'''
FOOT='''<div class="ft"><span class="s">Professional Scenting Solutions</span><span class="w">&nbsp; · &nbsp;WWW.KAYALUX.BG</span><div class="d">Kaya Lux fragrances are original compositions inspired by the perfumes listed. All trademarks belong to their respective owners.</div></div>'''
def page(css,body,name):
  open(P+name,'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{FF}{BASE}{PG}{HCSS}{css}</style></head><body><section class="pg"><div class="fr"></div><div class="fr2"></div>{HEAD()}{body}{FOOT}</section>{FIT}</body></html>')
EM=set([1,2,3,5,6,7,8,9,10,11,12,13,14,16,17,18,19,20,21,22,23,26,27,28,29,30,31])
def rowE(n,k,d,o):
  bs='100% auto' if n in EM else 'cover'
  return f'<div class="r"><div class="im" style="background-image:url(../img/e{n:02d}.jpg);background-size:{bs}"></div><div class="nb">{n}</div><div class="k">{k}</div><div class="o"><div data-fit="12">{orig(d,o)}</div></div></div>'
cssE='''.cols{position:absolute;left:10mm;right:10mm;top:31mm;display:flex;gap:3mm}.col{flex:1;min-width:0}
.r{position:relative;display:flex;align-items:center;height:4.75mm;margin-bottom:.3mm;border:.16mm solid rgba(201,171,95,.85);border-radius:2.4mm;overflow:hidden;background:linear-gradient(90deg,#15110c,#0b0a08 60%)}
.im{position:absolute;right:0;top:0;bottom:0;width:30mm;background-position:50% 50%;opacity:.72;-webkit-mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.35) 30%,rgba(0,0,0,.95) 70%);mask-image:linear-gradient(90deg,transparent 0%,rgba(0,0,0,.35) 30%,rgba(0,0,0,.95) 70%)}
.nb{position:relative;flex:none;width:6.6mm;height:3.7mm;margin-left:.55mm;border-radius:1.85mm;background:XG2;color:#1a1308;font-family:PF;font-weight:700;font-size:7.3pt;line-height:1;padding-bottom:.35mm;display:flex;align-items:center;justify-content:center}
.k{position:relative;flex:none;width:24mm;padding-left:1.6mm;font-family:PF;font-weight:600;font-size:7.2pt;letter-spacing:.06em;white-space:nowrap;color:XGL;text-shadow:0 0 .6mm #000}
.o{position:relative;flex:1;min-width:0;padding-left:1.3mm;border-left:.15mm solid rgba(201,171,95,.6);height:2.8mm;display:flex;align-items:center;margin-right:6mm}
.o>div{white-space:nowrap;display:flex;align-items:center;font-size:7pt;text-shadow:0 0 .5mm #000,0 0 1mm #000}'''.replace('XG2',G2).replace('XGL',GOLDL)
page(cssE,f'<div class="cols"><div class="col">{"".join(rowE(*x) for x in R[:18])}</div><div class="col">{"".join(rowE(*x) for x in R[18:])}</div></div>','list-E.html')
print('ok')
