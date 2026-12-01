from secs import SECS,TEMAS
L='<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es" rel="noopener" target="_blank">CC BY-NC-SA 4.0</a>'
rows=[]
def row(id_,t,lvl):
    pad=f' style="padding-left:{0.6+1.4*lvl}em;"'
    rows.append(f'<tr><td{pad}><a href="/@go/page/{id_}">{t}</a></td><td>{L}</td><td>Carlos Andreu Vilarroig</td></tr>')
row(175305,'Matemáticas I – Grado en Ingeniería Química (UPV)',0)
row(175308,'Preliminares',1)
for i,t in [(175310,'Portada'),(175312,'Página de información'),(175488,'Prefacio'),(175314,'Índice'),(175315,'Licencia')]: row(i,t,2)
bloques=[(175484,'Bloque 0: Introducción',[1,2]),(175306,'Bloque I: Álgebra lineal',[3,4,5,6,7,8]),(175318,'Bloque II: Cálculo diferencial e integral',[9,10,11,12,13,14])]
for bid,bt,ts in bloques:
    row(bid,bt,1)
    for n in ts:
        tid,tt=TEMAS[n]; row(tid,f'{n}: {tt}',2)
        for s,(sid,st) in sorted(SECS.items(),key=lambda x:tuple(map(int,x[0].split('.')))):
            if s.split('.')[0]==str(n): row(sid,f'{s}: {st}',3)
row(175307,'Material complementario',1)
for i,t in [(175489,'Formulario'),(175309,'Índice alfabético'),(175311,'Glosario'),(175313,'Licencias detalladas')]: row(i,t,2)
html=f'''<div class="box-note"><h5 class="box-legend"><span>Resumen</span></h5>
<p>Todo el contenido de este libro (textos, ejemplos, ejercicios, figuras y animaciones) es obra original de <strong>Carlos Andreu Vilarroig</strong> (Universitat Politècnica de València) y se publica bajo la licencia <strong>Creative Commons Reconocimiento-NoComercial-CompartirIgual 4.0 Internacional</strong> ({L}). No incluye fragmentos adaptados de otros libros.</p>
</div>

<h2>Qué permite la licencia</h2>
<p>Puedes <strong>compartir</strong> (copiar y redistribuir el material en cualquier medio o formato) y <strong>adaptar</strong> (remezclar, transformar y crear a partir del material) con estas condiciones:</p>
<ul>
<li><strong>Reconocimiento (BY):</strong> debes citar la autoría, enlazar la licencia e indicar si has hecho cambios.</li>
<li><strong>No comercial (NC):</strong> no puedes usar el material con fines comerciales.</li>
<li><strong>Compartir igual (SA):</strong> si remezclas o transformas el material, debes difundir tu obra con la misma licencia.</li>
</ul>
<p>Forma sugerida de citar el libro: <em>Andreu Vilarroig, C. Matemáticas I – Grado en Ingeniería Química (UPV). LibreTexts Español. Licencia CC BY-NC-SA 4.0.</em></p>

<h2>Licencias por página</h2>
<table class="mt-responsive-table" style="width:100%;">
<thead><tr><th>Página</th><th>Licencia</th><th>Autoría</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody>
</table>

<h2>Figuras, animaciones y herramientas</h2>
<ul>
<li>Las figuras estáticas se han generado con <a href="https://matplotlib.org" rel="noopener" target="_blank">Matplotlib</a> (licencia PSF/BSD) y las animaciones GIF, con <a href="https://www.manim.community" rel="noopener" target="_blank">Manim Community</a> (licencia MIT). Ambas son herramientas libres que no imponen condiciones sobre las imágenes producidas; las figuras y animaciones son obra original y comparten la licencia del libro.</li>
<li>Las fórmulas se muestran con <a href="https://www.mathjax.org" rel="noopener" target="_blank">MathJax</a> (licencia Apache 2.0), integrado en la plataforma LibreTexts.</li>
<li>Los recuadros «Para saber más» enlazan con otros libros de LibreTexts y de OpenStax. Esos libros no forman parte de esta obra y tienen sus propias licencias, indicadas en cada uno de ellos.</li>
</ul>
'''
open('licencias.html','w').write(html)
print(len(rows))
