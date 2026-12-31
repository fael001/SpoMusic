"""Recuperación por identificador exacto. Nunca usa la carátula de una playlist."""
from dataclasses import replace
from html.parser import HTMLParser
import json,re
from urllib.parse import urlencode
from functools import lru_cache
import catalogo as cat
from etiquetas import normalizar

class Datos(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta={}
        self.jsons=[]
        self.ld=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='meta':
            k=(a.get('property') or a.get('name') or '').lower()
            if k and a.get('content'):
                self.meta.setdefault(k,a['content'])
        if tag=='script':
            self.ld=a.get('type')=='application/ld+json'
    def handle_endtag(self,tag):
        if tag=='script':
            self.ld=False
    def handle_data(self,data):
        if self.ld:
            try:
                self.jsons.append(json.loads(data))
            except ValueError:
                pass

def anio(s):
    m=re.search(r'(?<!\d)(?:19|20)\d{2}(?!\d)',str(s))
    return m[0] if m else ''

def texto(v):
    if isinstance(v,dict):
        return texto(v.get('name'))
    if isinstance(v,list):
        return ', '.join(filter(None,map(texto,v)))
    return v.strip() if isinstance(v,str) else ''

def pagina(html,codigo):
    parser=Datos()
    parser.feed(html)
    meta=parser.meta
    campos={'imagen':meta.get('og:image') or meta.get('twitter:image',''),
            'anio':anio(meta.get('music:release_date','')),'isrc':meta.get('music:isrc','')}
    album=meta.get('music:album','')
    # Algunas fichas solo muestran el disco dentro de la descripción estructurada.
    partes=[v.strip() for v in meta.get('og:description','').split(' · ')]
    if len(partes)==4 and partes[2].casefold() in ('song','canción','faixa','chanson') and re.fullmatch(r'\d{4}',partes[3]):
        campos.update(disco=partes[1],anio=campos['anio'] or partes[3])
    if meta.get('music:album:track','').isdigit():
        campos['pista']=meta['music:album:track']
    for obj in parser.jsons:
        if not isinstance(obj,dict):
            continue
        for x in obj.get('@graph') or [obj]:
            if not isinstance(x,dict) or x.get('@type')!='MusicRecording':
                continue
            if '/track/' in str(x.get('url','')) and '/track/'+codigo not in x['url']:
                continue
            disco=x.get('inAlbum',{})
            if isinstance(disco,list):
                disco=next(iter(disco),{})
            if isinstance(disco,dict):
                album=disco.get('url') or album
                campos['disco']=texto(disco) or campos.get('disco','')
                campos['artista_album']=texto(disco.get('byArtist'))
            campos.update(genero=texto(x.get('genre')),compositor=texto(x.get('composer')),
                          isrc=texto(x.get('isrcCode')) or campos['isrc'],
                          anio=anio(x.get('datePublished')) or campos['anio'])
            if not campos['imagen']:
                campos['imagen']=x.get('image')
    if not cat.imagen_spotify(campos['imagen']):
        campos['imagen']=''
    match=re.search(r'(?:/album/|spotify:album:)([a-zA-Z0-9]{22})(?:$|[?#/])',str(album))
    return campos,match[1] if match else ''

@lru_cache(maxsize=128)
def ficha(tipo,ident):
    url='https://open.spotify.com/'+tipo+'/'+ident
    return json.loads(cat.leer('https://open.spotify.com/oembed?'+urlencode({'url':url}),250_000))

def completar(t,**datos):
    return replace(t,**{k:v for k,v in datos.items() if v and not getattr(t,k)})

def recuperar(t,video=None,existente=b'',cancelar=lambda:None):
    if t.archivo or not re.fullmatch(r'[a-zA-Z0-9]{22}',t.codigo):
        return t,existente
    original='https://open.spotify.com/track/'+t.codigo
    t=replace(t,enlace_origen=original)
    urls=[t.imagen]
    if not (t.disco and t.anio and (t.imagen or existente)):
        cancelar()
        try:
            extra=cat.importar('spotify:track:'+t.codigo)[1][0]
            urls.append(extra.imagen)
            t=completar(t,disco=extra.disco,anio=extra.anio,isrc=extra.isrc,pista=extra.pista,
                        volumen=extra.volumen,artista_album=extra.artista_album)
        except (ValueError,OSError,KeyError,IndexError,TypeError,AttributeError):
            pass
    if not t.disco or not t.anio or not (any(urls) or existente):
        cancelar()
        try:
            datos,album=pagina(cat.leer(original).decode('utf-8','replace'),t.codigo)
            urls.append(datos.pop('imagen',''))
            t=completar(t,**datos)
            if album and not t.disco:
                a=ficha('album',album)
                urls.append(a.get('thumbnail_url'))
                t=completar(t,disco=texto(a.get('title')))
        except (ValueError,OSError,KeyError,TypeError,AttributeError):
            pass
    if video:
        t=completar(t,disco=texto(video.get('album')),artista_album=texto(video.get('album_artist')),
                    anio=anio(video.get('release_year')),genero=texto(video.get('genre')),
                    compositor=texto(video.get('composer')),isrc=texto(video.get('isrc')))
    if existente:
        return t,existente
    usados=set()
    def descargar(url):
        if not cat.imagen_spotify(url) or url in usados:
            return b''
        usados.add(url)
        cancelar()
        try:
            return normalizar(cat.leer(url,12_000_000))
        except (ValueError,OSError):
            return b''
    for url in urls:
        img=descargar(url)
        if img:
            return t,img
    cancelar()
    try:
        url=ficha('track',t.codigo).get('thumbnail_url')
    except (ValueError,OSError,AttributeError):
        return t,b''
    return t,descargar(url)
