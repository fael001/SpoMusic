"""Lectura pública de fichas musicales y clasificación de resultados."""
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
import json, re, unicodedata, ssl, socket
import certifi

@dataclass(frozen=True)
class Cancion:
    codigo: str
    titulo: str
    artista: str = ''
    segundos: float = 0
    disco: str = ''
    anio: str = ''
    imagen: str = ''
    archivo: str = ''
    numero: int = 1
    artista_album: str = ''
    genero: str = ''
    compositor: str = ''
    copyright: str = ''
    isrc: str = ''
    volumen: str = ''
    pista: str = ''
    enlace_origen: str = ''
    comentario: str = ''

def enlace(valor):
    valor = valor.strip()
    if valor.startswith('spotify:'):
        ruta = valor[8:].replace(':','/')
    else:
        url = urlsplit(valor)
        if url.scheme != 'https' or url.netloc.lower() != 'open.spotify.com':
            raise ValueError('Usa un enlace de open.spotify.com o una URI spotify:')
        ruta = url.path.strip('/')
    m = re.fullmatch(r'(?:(?:intl-[a-zA-Z-]+|embed)/)?(track|album|playlist)/([a-zA-Z0-9]{22})',ruta)
    if not m:
        raise ValueError('Se espera una canción, un álbum o una playlist.')
    return m.groups()

def contexto_https():
    # Conserva verificación de nombre y cadena de confianza; añade raíces públicas
    # empaquetadas para no depender solo de los certificados locales de Windows.
    ctx = ssl.create_default_context()
    ctx.load_verify_locations(cafile=certifi.where())
    return ctx

def leer(url, limite=6_000_000):
    req = Request(url, headers={'User-Agent':'FAEL-Audio/0.2.1 (Windows; personal desktop player)'})
    try:
        with urlopen(req,timeout=20,context=contexto_https()) as r:
            data = r.read(limite+1)
    except HTTPError as exc:
        raise ValueError(f'El servicio respondió con HTTP {exc.code}. Revisa el acceso o inténtalo más tarde.') from exc
    except (TimeoutError,URLError) as exc:
        causa = getattr(exc, 'reason', exc)
        host = urlsplit(url).hostname
        if isinstance(causa, ssl.SSLCertVerificationError):
            mensaje = f'No se pudo verificar el certificado HTTPS de {host}. Comprueba fecha y certificados de Windows.'
        elif isinstance(causa, socket.gaierror):
            mensaje = f'No se pudo resolver el DNS de {host}.'
        elif isinstance(causa, TimeoutError):
            mensaje = f'Tiempo de espera agotado al consultar {host}.'
        else:
            mensaje = f'Error de conexión HTTPS con {host}: {type(causa).__name__}.'
        raise ValueError(mensaje) from exc
    if len(data)>limite:
        raise ValueError('La respuesta supera el límite de tamaño.')
    return data

class Ficha(HTMLParser):
    activo = False
    contenido = ''
    def handle_starttag(self, tag, attrs):
        self.activo = tag == 'script' and dict(attrs).get('id') == '__NEXT_DATA__'
    def handle_endtag(self, tag):
        if tag=='script':
            self.activo=False
    def handle_data(self, data):
        if self.activo:
            self.contenido += data

def imagen_spotify(url):
    if not isinstance(url,str):
        return False
    u=urlsplit(url)
    return (u.scheme=='https' and (u.netloc in ('i.scdn.co','image-cdn.spotifycdn.com')
        or bool(re.fullmatch(r'image-cdn-[a-z0-9-]+\.spotifycdn\.com',u.netloc)))
        and bool(re.fullmatch(r'/image/[a-zA-Z0-9_-]+',u.path)))

def portada(obj):
    def opciones(v):
        if isinstance(v,list):
            for x in v:
                yield from opciones(x)
        elif isinstance(v,dict):
            if imagen_spotify(v.get('url')):
                yield int(v.get('width') or v.get('maxWidth') or 0),v['url']
            for k in ('sources','image','images','coverArt'):
                if k in v:
                    yield from opciones(v[k])
        elif imagen_spotify(v):
            yield 0,v
    fuentes=[obj.get(k) for k in ('coverArt','visualIdentity','images','image','album','albumOfTrack')]
    return max(opciones(fuentes),default=(0,''))[1]

def interpretar(html,tipo,ident):
    p=Ficha()
    p.feed(html)
    if not p.contenido:
        raise ValueError('Spotify no devolvió una ficha pública. Comprueba el enlace o la privacidad.')
    raiz=json.loads(p.contenido)
    try:
        obj=raiz['props']['pageProps']['state']['data']['entity']
    except (KeyError,TypeError):
        raise ValueError('La estructura de Spotify cambió o el contenido no está disponible.') from None
    if not isinstance(obj,dict) or obj.get('type',tipo)!=tipo:
        raise ValueError('No se pudo identificar el contenido.')
    nombre=obj.get('name') or obj.get('title') or 'Selección'
    lote=tipo!='track'
    filas=(obj.get('trackList') or []) if lote else [obj]
    resultado=[]
    for pos,item in enumerate(filas,1):
        uri=item.get('uri') or ''
        if uri and not uri.startswith('spotify:track:'):
            continue
        clave=(uri.split(':')[-1] or item.get('id')) if lote else ident
        titulo=item.get('title') or item.get('name')
        artistas=item.get('artists') or item.get('subtitle') or ''
        if isinstance(artistas,list):
            artistas=', '.join(a.get('name','') if isinstance(a,dict) else str(a) for a in artistas)
        if not titulo or not artistas or not re.fullmatch('[A-Za-z0-9]{22}',str(clave)):
            continue
        d=item.get('duration') or item.get('durationMs') or 0
        disco=nombre if tipo=='album' else (item.get('album') or item.get('albumOfTrack') or item.get('albumName') or {})
        if isinstance(disco,dict):
            disco=disco.get('name','')
        year=re.search(r'\b(?:19|20)\d{2}\b',str(item.get('releaseDate') or (obj.get('releaseDate') if tipo=='album' else '')))
        resultado.append(Cancion(clave,titulo,artistas,float(d)/1000,disco,year[0] if year else '',
                                  portada(item) or (portada(obj) if tipo=='album' else ''),numero=pos,
                                  artista_album=str(obj.get('subtitle') or '') if tipo=='album' else '',
                                  isrc=str(item.get('isrc') or ''),volumen=str(item.get('discNumber') or ''),
                                  pista=str(item.get('trackNumber') or '')))
    if not resultado:
        raise ValueError('No hay canciones públicas identificables en este enlace.')
    avisos=[]
    if len(filas)>=100 or (obj.get('totalTracks') or 0)>len(filas):
        avisos.append('La ficha puede estar incompleta. Solo se incluyen las pistas visibles.')
    if len(filas)!=len(resultado):
        avisos.append(f'{len(filas)-len(resultado)} elementos omitidos sin información de canción.')
    return nombre,resultado,' '.join(avisos)

def importar(valor):
    tipo,ident=enlace(valor)
    pagina=leer(f'https://open.spotify.com/embed/{tipo}/{ident}')
    return interpretar(pagina.decode('utf-8'),tipo,ident)

def local(archivo):
    from mutagen import File
    p=Path(archivo).absolute()
    if not p.is_file():
        raise ValueError('El archivo no existe.')
    try:
        audio=File(p,easy=True)
        tags=audio.tags if audio and audio.tags else {}
        dur=getattr(getattr(audio,'info',None),'length',0)
    except Exception:
        tags,dur={},0
    autor,_,titulo=p.stem.rpartition(' - ')
    def campo(k,default=''):
        return str((tags.get(k) or [default])[0])
    return Cancion(str(p),campo('title',titulo),campo('artist',autor),dur,campo('album'),campo('date')[:4],archivo=str(p))

def palabras(texto):
    return set(re.findall(r'[^\W_]+',''.join(c for c in unicodedata.normalize('NFKD',texto.casefold()) if not unicodedata.combining(c))))

def puntuar(pista,video):
    titulo=palabras(video.get('title') or '')
    canal=palabras(video.get('channel') or video.get('uploader') or '')
    deseado=palabras(pista.titulo)
    autor=palabras(re.split(r',| & | feat\.? ',pista.artista,flags=re.I)[0])
    especiales={'cover','instrumental','remix','karaoke','live','vivo','acoustic','acustico','sped','slowed','8d','nightcore','reverb','tribute','homenaje','demo','mix','unplugged','extended'}
    if (titulo-deseado-autor)&especiales or not autor or not deseado:
        return -1
    coincidencia=len(deseado&titulo)/len(deseado)
    if coincidencia<0.85 or not autor.issubset(titulo|canal):
        return -1
    d=video.get('duration')
    if not d or not pista.segundos:
        return -1
    delta=abs(float(d)-pista.segundos)
    if delta>min(12,max(4,pista.segundos*0.04)):
        return -1
    return round(75*coincidencia+10*autor.issubset(canal)+5*('audio' in titulo)+10-delta,2)
