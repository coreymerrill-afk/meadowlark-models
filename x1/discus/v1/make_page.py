import markdown, os
D = '/workspace/mm-discus/x1/discus'
def md(name):
    t = open(os.path.join(D, name)).read()
    return markdown.markdown(t, extensions=['tables'])

svg = r'''
<svg id="ring" viewBox="-1700 -1700 3400 3400" width="100%" style="max-width:620px;background:#eef5ea;border-radius:12px">
  <g id="back">
    <path d="M -1368 1 A 1368 1368 0 0 0 1368 1 Z" fill="#d9b77a" stroke="#333"/>
    <path d="M -1250 1 A 1250 1250 0 0 0 1250 1" fill="none" stroke="#fff" stroke-width="50"/>
    <g class="shot" opacity="0">
      <path d="M -1249 1 A 1249 1249 0 0 0 1249 1 L 1067 1 A 1067 1067 0 0 1 -1067 1 Z" fill="#9ec5e8" stroke="#2b6ca3"/>
    </g>
  </g>
  <g id="front">
    <path d="M -1368 -1 A 1368 1368 0 0 1 1368 -1 Z" fill="#e2c48f" stroke="#333"/>
    <path d="M -1250 -1 A 1250 1250 0 0 1 1250 -1" fill="none" stroke="#fff" stroke-width="50"/>
    <g class="shot" opacity="0">
      <path d="M -1249 -1 A 1249 1249 0 0 1 1249 -1 L 1067 -1 A 1067 1067 0 0 0 -1067 -1 Z" fill="#9ec5e8" stroke="#2b6ca3"/>
      <path d="M -610 -1067 A 1067 1067 0 0 1 610 -1067 L 545 -951 A 1140 1140 0 0 0 -545 -951 Z" fill="#fff" stroke="#333"/>
    </g>
  </g>
  <line x1="-1500" y1="0" x2="1500" y2="0" stroke="red" stroke-dasharray="30 20" stroke-width="6"/>
  <rect x="1300" y="-25" width="750" height="51" fill="#fff" stroke="#333"/>
  <rect x="-2050" y="-25" width="750" height="51" fill="#fff" stroke="#333"/>
  <text x="0" y="-1500" text-anchor="middle" font-size="90" id="lbl">Open: discus</text>
</svg>
'''
html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Portable folding discus / shot put ring - X1</title>
<style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:0;color:#1d1d1f;background:#fafafa;line-height:1.5}}
header{{background:#1f3b2d;color:#fff;padding:18px 16px}}
main{{max-width:1100px;margin:auto;padding:16px}}
section{{background:#fff;border:1px solid #e3e3e3;border-radius:12px;padding:16px;margin:16px 0}}
h1{{margin:0;font-size:1.6rem}} h2{{margin-top:0}}
img{{max-width:100%;height:auto;border:1px solid #ddd;border-radius:8px}}
table{{border-collapse:collapse;width:100%;font-size:.92rem;display:block;overflow-x:auto}}
th,td{{border:1px solid #ddd;padding:6px 8px;text-align:left;vertical-align:top}}
th{{background:#f1f1f1}}
button{{font-size:1rem;padding:10px 16px;margin:4px;border-radius:8px;border:1px solid #1f3b2d;background:#fff;cursor:pointer}}
button.on{{background:#1f3b2d;color:#fff}}
#front{{transition:transform 1s ease; transform-box: view-box; transform-origin: 0 0;}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px}}
.note{{background:#fff7e0;border-left:4px solid #e0a800;padding:8px 12px}}
</style></head><body>
<header><h1>Portable folding discus ring that converts to shot put</h1>
<div>Concept and build plan for the ACMER X1 Ultra. Designed to NFHS rules, with World Athletics noted. Nothing purchased.</div></header>
<main>
<section><h2>Model</h2>
<p>Use the buttons to open or fold the ring, and to drop in the shot put insert and toeboard.</p>
<div><button id="bOpen" class="on">Open</button><button id="bFold">Folded</button> <button id="bDiscus" class="on">Discus</button><button id="bShot">Shot put</button></div>
<div style="display:flex;justify-content:center">{svg}</div>
<p class="note">The folded view shows the back half swung over onto the front half around the hinge on the fold line. Folded size is about 2740 x 1370 x 136 mm.</p>
</section>
<section><h2>Drawings</h2><div class="grid">
<figure><img src="plan-view.png" alt="Plan view"><figcaption>Plan view</figcaption></figure>
<figure><img src="cross-section.png" alt="Cross-section"><figcaption>Cross-section</figcaption></figure>
<figure><img src="fold-hinge-detail.png" alt="Fold and hinge"><figcaption>Fold and hinge</figcaption></figure>
<figure><img src="shot-insert-toeboard.png" alt="Shot insert and toeboard"><figcaption>Shot insert and toeboard</figcaption></figure>
<figure><img src="grass-setup.png" alt="Grass setup"><figcaption>Grass setup</figcaption></figure>
</div></section>
<section id="concept">{md('CONCEPT.md')}</section>
<section id="design">{md('DESIGN.md')}</section>
<section id="bom">{md('BOM.md')}</section>
<section id="cut">{md('CUT-LIST.md')}<p>DXF: {' '.join(f'<a href="dxf/discus-nest-sheet-{i}.dxf">sheet {i}</a>' for i in range(1,8))}</p>
<div class="grid">{''.join(f'<img src="nest-sheet-{i}.png" alt="Nest sheet {i}">' for i in range(1,8))}</div></section>
<section id="steps">{md('BUILD-STEPS.md')}</section>
</main>
<script>
const front=document.getElementById('front'), lbl=document.getElementById('lbl');
const B=id=>document.getElementById(id);
let folded=false, shot=false;
function upd(){{
  front.style.transform = folded ? 'scale(1,-1)' : 'none';
  document.querySelectorAll('.shot').forEach(g=>g.setAttribute('opacity', shot && !folded ? 1 : 0));
  lbl.textContent = (folded?'Folded':'Open') + ': ' + (shot?'shot put':'discus');
  B('bOpen').classList.toggle('on',!folded); B('bFold').classList.toggle('on',folded);
  B('bDiscus').classList.toggle('on',!shot); B('bShot').classList.toggle('on',shot);
}}
B('bOpen').onclick=()=>{{folded=false;upd()}}; B('bFold').onclick=()=>{{folded=true;upd()}};
B('bDiscus').onclick=()=>{{shot=false;upd()}}; B('bShot').onclick=()=>{{shot=true;upd()}};
upd();
</script>
</body></html>'''
open(os.path.join(D, 'index.html'), 'w').write(html)
print('page written', len(html))
