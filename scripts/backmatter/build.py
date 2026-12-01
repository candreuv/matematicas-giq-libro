import unicodedata, html
from secs import SECS, TEMAS, link
from glos import G, IDX_EXTRA
def key(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
def e(s): return html.escape(s,quote=False)
# ---- Glosario
assert len({t for t,_,_ in G})==len(G), [t for t in {t for t,_,_ in G} if sum(1 for x in G if x[0]==t)>1]
rows=[]
for t,s,d in sorted(G,key=lambda x:key(x[0])):
    assert s in SECS,s
    rows.append(f'<tr><td data-th="Word(s)">{e(t)}</td><td data-th="Definition">{e(d)}</td><td data-th="Image"></td><td data-th="Caption"></td><td data-th="Link">{link(s,"Sección "+s)}</td><td data-th="Source"></td></tr>')
glos=('<p>Definiciones breves de los términos técnicos que aparecen en el libro, ordenadas alfabéticamente. La columna «Enlace» lleva con la sección en la que se estudia cada término. Cuando uno de estos términos aparece en una página, se puede pasar el cursor por encima para ver su definición.</p>\n'
'<table class="mt-table-big glossaryTable mt-responsive-table">\n<caption>Términos del glosario</caption>\n<thead><tr><th scope="col">Término(s)</th><th scope="col">Definición</th><th scope="col">Imagen</th><th scope="col">Pie</th><th scope="col">Enlace</th><th scope="col">Fuente</th></tr></thead>\n<tbody id="glossaryTable">\n'+'\n'.join(rows)+'\n</tbody>\n</table>\n')
open('glosario.html','w').write(glos)
# ---- Índice
idx={}
for t,s,_ in G: idx.setdefault(t,set()).add(s)
for t,ss in IDX_EXTRA: idx.setdefault(t,set()).update(ss)
def sk(s): a,b=s.split('.'); return (int(a),int(b))
letters={}
for t in sorted(idx,key=key):
    L=key(t)[0].upper()
    letters.setdefault(L,[]).append(t)
nav=' · '.join(f'<a href="#letra-{L}">{L}</a>' for L in letters)
out=[f'<p>Índice alfabético de los conceptos, teoremas y métodos del libro. Cada número es un enlace a la sección correspondiente; pasa el cursor sobre él para ver su título.</p>\n<p style="text-align:center;font-size:1.15em;">{nav}</p>']
for L,ts in letters.items():
    out.append(f'<h2 id="letra-{L}">{L}</h2>\n<ul class="indice-alfabetico" style="list-style:none;padding-left:0;columns:2 280px;column-gap:2em;">')
    for t in ts:
        out.append(f'<li style="break-inside:avoid;margin-bottom:.25em;">{e(t)}: '+', '.join(link(s) for s in sorted(idx[t],key=sk))+'</li>')
    out.append('</ul>')
open('indice.html','w').write('\n'.join(out)+'\n')
print(len(G),len(idx),list(letters))
