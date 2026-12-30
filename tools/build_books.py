#!/usr/bin/env python3
"""Rebuilds the generated blocks on the Books and Proof pages (EN/FR/ES/PT) from data/books.json.
To add a book: add an entry to data/books.json (cover, photo, links, texts), drop its images in /img, then run:
    python3 tools/build_books.py
Blocks sit between <!--books:start--> / <!--books:end--> and <!--bookproof:start--> / <!--bookproof:end-->."""
import json, re, html, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((root/'data/books.json').read_text())['books']
L = {
 'en': dict(prefix='', h='Books we\'ve worked on', by='by', amazon='View on Amazon', did='What we did', proof='See the before and after', store='Opens {store} in a new tab',
            rh='Author review', bh='Before and after: {t}', kh='Categories and keywords: {t}', open='Open full size: {c}', books='/books', proofp='/proof', cs='Case study', inwords='In his own words', bef='Before', aft='After', evid='The work, page by page', vid='His video', vidp='A short video made for Donald\'s Facebook page, shown with his permission.'),
 'fr': dict(prefix='/fr', h='Livres sur lesquels nous avons travaillé', by='de', amazon='Voir sur Amazon', did='Ce que nous avons fait', proof='Voir l\'avant et l\'après', store='Ouvre {store} dans un nouvel onglet',
            rh='Avis d\'un auteur', bh='Avant et après : {t}', kh='Catégories et mots-clés : {t}', open='Ouvrir en grand : {c}', books='/fr/books', proofp='/fr/proof', cs='Étude de cas', inwords='Dans ses mots', bef='Avant', aft='Après', evid='Le travail, page par page', vid='Sa vidéo', vidp='Une courte vidéo réalisée pour la page Facebook de Donald, présentée avec son accord.'),
 'es': dict(prefix='/es', h='Libros en los que hemos trabajado', by='de', amazon='Ver en Amazon', did='Lo que hicimos', proof='Ver el antes y el después', store='Abre {store} en una pestaña nueva',
            rh='Opinión de un autor', bh='Antes y después: {t}', kh='Categorías y palabras clave: {t}', open='Abrir a tamaño completo: {c}', books='/es/books', proofp='/es/proof', cs='Caso práctico', inwords='En sus palabras', bef='Antes', aft='Después', evid='El trabajo, página por página', vid='Su vídeo', vidp='Un vídeo breve hecho para la página de Facebook de Donald, mostrado con su permiso.'),
 'pt': dict(prefix='/pt', h='Livros em que trabalhámos', by='de', amazon='Ver na Amazon', did='O que fizemos', proof='Ver o antes e o depois', store='Abre {store} num novo separador',
            rh='Opinião de um autor', bh='Antes e depois: {t}', kh='Categorias e palavras-chave: {t}', open='Abrir em tamanho real: {c}', books='/pt/books', proofp='/pt/proof', cs='Estudo de caso', inwords='Nas suas palavras', bef='Antes', aft='Depois', evid='O trabalho, página a página', vid='O seu vídeo', vidp='Um vídeo curto feito para a página de Facebook do Donald, mostrado com a sua autorização.'),
}
e = html.escape
def book_card(b, lg):
    t = L[lg]
    return (f'<article class="bk" id="{b["id"]}"><a class="bk-cover" href="{e(b["amazon_url"])}" target="_blank" rel="noopener" aria-label="{e(b["title"])}: {e(t["amazon"])}">'
        f'<img src="{b["cover"]}" width="474" height="712" alt="{e(t["by"])} {e(b["author"])}: {e(b["title"])}" loading="lazy"></a>'
        f'<div class="bk-body"><h3><em>{e(b["title"])}</em></h3>'
        f'<p class="bk-by"><img src="{b["photo"]}" width="48" height="48" alt="{e(b["author"])}" loading="lazy"><span>{e(t["by"])} <a href="{e(b["author_url"])}" target="_blank" rel="noopener">{e(b["author"])}</a></span></p>'
        f'<p class="bk-about">{e(b["about"][lg])}</p>'
        f'<p class="bk-did"><strong>{e(t["did"])}</strong>{e(b["did"][lg])}</p>'
        f'<div class="bk-actions"><a class="btn btn-solid" href="{e(b["amazon_url"])}" target="_blank" rel="noopener" title="{e(t["store"].format(store=b["amazon_store"]))}">{e(t["amazon"])}</a>'
        f'<a class="more" href="{t["proofp"]}#{b["proof_anchor"]}">{e(t["proof"])}</a></div></div></article>')
def books_block(lg):
    t = L[lg]
    return ('<!--books:start--><section class="sec sec-white" id="worked-on"><div class="wrap"><div class="sec-head"><h2>'+e(t['h'])+'</h2></div><div class="bk-list">'
            + ''.join(book_card(b, lg) for b in data) + '</div></div></section><!--books:end-->')
def fig(img, cap, alt, t, w, h, extra=''):
    return (f'<figure class="fig{extra}"><button type="button" data-full="{img}" data-cap="{e(cap)}" aria-label="{e(t["open"].format(c=alt))}">'
            f'<img width="{w}" height="{h}" src="{img}" alt="{e(alt)}" loading="lazy"></button><figcaption>{e(cap)}</figcaption></figure>')
def proof_block(lg):
    from PIL import Image
    t = L[lg]; out = ['<!--bookproof:start-->']
    for b in data:
        p, pt = b['proof'], b['proof_text']
        def f(key, label=None):
            src = p[key] if isinstance(p[key], str) else p[key]['img']
            im = Image.open(root/src.lstrip('/'))
            cap = pt[key][lg]
            if key == 'review': cap = cap.format(date=p['review']['date'][lg])
            tag = f'<span class="cs-tag">{e(label)}</span>' if label else ''
            return (f'<figure class="fig">{tag}<button type="button" data-full="{src}" data-cap="{e(cap)}" aria-label="{e(t["open"].format(c=cap))}">'
                    f'<img width="{im.width}" height="{im.height}" src="{src}" alt="{e(cap)}" loading="lazy"></button><figcaption>{e(cap)}</figcaption></figure>')
        facts = ''.join(f'<li><b>{e(n)}</b><span>{e(x[lg])}</span></li>' for n, x in b['facts'])
        out.append(
          f'<section class="cs" id="{b["proof_anchor"]}"><div class="wrap">'
          f'<div class="cs-head"><a class="cs-cover" href="{e(b["amazon_url"])}" target="_blank" rel="noopener"><img src="{b["cover"]}" width="474" height="712" alt="{e(b["title"])}" loading="lazy"></a>'
          f'<div><p class="cs-kicker">{e(t["cs"])}</p><h2><em>{e(b["title"])}</em></h2>'
          f'<p class="cs-by"><img src="{b["photo"]}" width="44" height="44" alt="{e(b["author"])}" loading="lazy"><span>{e(b["author"])} &middot; {e(b["genre"][lg])}</span></p>'
          f'<p class="cs-did">{e(b["did"][lg])}</p><ul class="cs-facts">{facts}</ul>'
          f'<a class="btn btn-gold" href="{e(b["amazon_url"])}" target="_blank" rel="noopener">{e(t["amazon"])}</a></div></div>'
          f'<h3 class="cs-h">{e(t["inwords"])}</h3><div class="cs-quote">{f("review")}</div>'
          f'<h3 class="cs-h">{e(t["bef"])} / {e(t["aft"])}</h3><div class="cs-two">{f("before", t["bef"])}{f("after", t["aft"])}</div>'
          f'<h3 class="cs-h">{e(t["evid"])}</h3><div class="cs-grid">{f("description")}{f("author_page")}{f("categories")}{f("keywords")}{f("submitted")}</div>'
          f'<h3 class="cs-h">{e(t["vid"])}</h3><div class="cs-video"><div class="vslots" style="--cols:1"><div class="vhost" data-slot="don-books" data-title="Donald Bennett"></div></div></div>'
          f'</div></section>')
    out.append('<!--bookproof:end-->'); return ''.join(out)
LINK = '<link rel="stylesheet" href="/showcase.css">'
def patch(path, lg, kind):
    s = path.read_text()
    if LINK not in s: s = s.replace('</head>', LINK + '</head>', 1)
    if kind == 'books':
        blk, a, z = books_block(lg), '<!--books:start-->', '<!--books:end-->'; anchor = '</section><section class="sec sec-mist">'
    else:
        blk, a, z = proof_block(lg), '<!--bookproof:start-->', '<!--bookproof:end-->'; anchor = '<section class="sec sec-white"><div class="wrap"><div class="pgroup" id="certificates">'
    if a in s: s = re.sub(re.escape(a)+'.*?'+re.escape(z), lambda m: blk, s, flags=re.S)
    elif kind == 'books':
        i = s.index(anchor)+len('</section>'); s = s[:i]+blk+s[i:]
    else:
        i = s.index(anchor); s = s[:i]+blk+s[i:]
    path.write_text(s)
for lg in L:
    d = root/L[lg]['prefix'].lstrip('/')
    patch(d/'books.html', lg, 'books'); patch(d/'proof.html', lg, 'proof')
print('ok')
