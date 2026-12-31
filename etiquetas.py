"""Lectura, combinación y comprobación de metadatos en los cinco formatos."""
import base64
from dataclasses import replace
from pathlib import Path
import re

from mutagen import File
from mutagen.flac import Picture
from mutagen.id3 import (TIT2,TPE1,TALB,TDRC,TRCK,TPE2,TCON,TCOM,TCOP,TSRC,
                         TPOS,COMM,APIC,USLT,WOAS,TXXX)
from mutagen.mp4 import MP4Cover
from PyQt6.QtCore import QByteArray,QBuffer,QIODevice,Qt,QSize
from PyQt6.QtGui import QImageReader,QImage

# Campo interno, ID3, MP4, comentario Vorbis
CAMPOS=(
    ('titulo',TIT2,'©nam','title'),('artista',TPE1,'©ART','artist'),
    ('disco',TALB,'©alb','album'),('anio',TDRC,'©day','date'),
    ('artista_album',TPE2,'aART','albumartist'),('genero',TCON,'©gen','genre'),
    ('compositor',TCOM,'©wrt','composer'),('copyright',TCOP,'cprt','copyright'),
    ('isrc',TSRC,'----:com.apple.iTunes:ISRC','isrc'),
    ('volumen',TPOS,'disk','discnumber'),('pista',TRCK,'trkn','tracknumber'),
    ('enlace_origen',WOAS,'----:com.apple.iTunes:SOURCE','source'),
    ('comentario',COMM,'©cmt','comment'),('letra',USLT,'©lyr','lyrics'),
)

def normalizar(datos):
    """Verifica el contenido y prepara una portada compatible con reproductores ID3."""
    if not datos or len(datos)>16_000_000:
        return b''
    buf=QBuffer()
    buf.setData(datos)
    buf.open(QIODevice.OpenModeFlag.ReadOnly)
    lector=QImageReader(buf)
    if bytes(lector.format()) not in (b'jpeg',b'jpg',b'png',b'webp',b'bmp',b'gif'):
        return b''
    dim=lector.size()
    if dim.width()<1 or dim.height()<1 or dim.width()*dim.height()>32_000_000:
        return b''
    if max(dim.width(),dim.height())>1500:
        lector.setScaledSize(dim.scaled(QSize(1500,1500),Qt.AspectRatioMode.KeepAspectRatio))
    lector.setAutoTransform(True)
    img=lector.read()
    if img.isNull():
        return b''
    if datos.startswith(b'\xff\xd8\xff') and img.size()==dim and len(datos)<=2_000_000 and datos.endswith(b'\xff\xd9'):
        return bytes(datos)
    out=QBuffer()
    out.open(QIODevice.OpenModeFlag.WriteOnly)
    if not img.convertToFormat(QImage.Format.Format_RGB888).save(out,'JPEG',93):
        return b''
    return bytes(out.data())

def _cadena(v):
    if isinstance(v,tuple):
        return '/'.join(str(x) for x in v if x)
    if isinstance(v,bytes):
        return v.decode('utf-8','replace')
    return str(v).strip()

def leer(path):
    f=File(path)
    if f is None or f.tags is None:
        return {},b''
    tags=f.tags
    campos={}
    imagen=b''
    id3=hasattr(tags,'getall')
    mp4=f.__class__.__name__=='MP4'
    for nombre,frame,atom,vorbis in CAMPOS:
        if id3:
            vals=tags.getall(frame.__name__)
            vals=[str(v) if frame!=COMM else str(v.text[0]) for v in vals if frame!=COMM or v.text]
        else:
            vals=tags.get(atom if mp4 else vorbis,[])
        if vals:
            texto=_cadena(vals[0])
            if texto:
                campos[nombre]=texto
    if id3:
        pics=tags.getall('APIC')
        if pics:
            imagen=min(pics,key=lambda p:p.type!=3).data
    elif mp4:
        imagen=bytes((tags.get('covr') or [b''])[0])
    else:
        pics=list(getattr(f,'pictures',[]))
        for b in tags.get('metadata_block_picture',[]):
            try:
                pics.append(Picture(base64.b64decode(b)))
            except Exception:
                continue
        if pics:
            imagen=min(pics,key=lambda p:p.type!=3).data
        elif tags.get('coverart'):
            try:
                imagen=base64.b64decode(tags['coverart'][0])
            except ValueError:
                pass
    return campos,imagen

def local(t):
    try:
        campos,img=leer(Path(t.archivo))
    except Exception:
        return t,b'',''
    letra=campos.pop('letra','')
    return replace(t,**campos),normalizar(img),letra

def escribir(path,t,jpg=b'',texto='',solo_faltantes=False):
    f=File(path)
    if f is None or not f.info.length:
        raise ValueError('No hay audio reconocible para etiquetar.')
    dur=f.info.length
    if f.tags is None:
        f.add_tags()
    prev,arte=leer(path) if solo_faltantes else ({},b'')
    id3=hasattr(f.tags,'getall')
    mp4=f.__class__.__name__=='MP4'
    escritos={}
    for campo,frame,atom,vkey in CAMPOS:
        valor=texto if campo=='letra' else getattr(t,campo)
        if campo=='pista' and not valor:
            valor=str(t.numero)
        if not valor or campo in prev:
            continue
        valor=str(valor).replace('\0','').strip()
        if not valor:
            continue
        if campo in ('volumen','pista') and not re.fullmatch(r'\d+(?:/\d+)?',valor):
            continue
        if id3:
            if frame==WOAS:
                f.tags.add(WOAS(url=valor))
            elif frame in (COMM,USLT):
                f.tags.add(frame(encoding=1,lang='und',desc='',text=valor))
            else:
                f.tags.add(frame(encoding=1,text=[valor]))
        elif mp4:
            if atom in ('trkn','disk'):
                parts=[int(n) for n in valor.split('/')]
                if max(parts)>65535:
                    continue
                f[atom]=[(parts[0],parts[1] if len(parts)>1 else 0)]
            elif atom.startswith('----'):
                f[atom]=[valor.encode('utf-8')]
            else:
                f[atom]=[valor]
        else:
            f[vkey]=[valor]
        escritos[campo]=valor
    nueva=bool(jpg and not normalizar(arte))
    if nueva:
        if id3:
            f.tags.add(APIC(encoding=1,mime='image/jpeg',type=3,desc='',data=jpg))
        elif mp4:
            f['covr']=[MP4Cover(jpg,imageformat=MP4Cover.FORMAT_JPEG)]
        else:
            imagen=QImage.fromData(jpg)
            pic=Picture()
            pic.type=3
            pic.mime='image/jpeg'
            pic.width,pic.height,pic.depth=imagen.width(),imagen.height(),24
            pic.data=jpg
            if path.suffix.lower()=='.flac':
                f.add_picture(pic)
            else:
                f['metadata_block_picture']=[base64.b64encode(pic.write()).decode()]
    if not escritos and not nueva:
        return False
    if id3:
        f.save(v2_version=3)
    else:
        f.save()
    campos,portada=leer(path)
    fallos=[k for k in escritos if not campos.get(k)]
    for k in ('titulo','artista','disco','artista_album','isrc'):
        if k in escritos and campos.get(k)!=escritos[k]:
            fallos.append(k)
    if (nueva and portada!=jpg) or (arte and not nueva and portada!=arte):
        fallos.append('portada')
    if abs(File(path).info.length-dur)>.05:
        fallos.append('duración')
    if fallos:
        raise ValueError('No se pudo verificar '+', '.join(sorted(set(fallos))))
    return True
