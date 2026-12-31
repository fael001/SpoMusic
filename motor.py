"""Motor local. No depende del proyecto Sunnify ni de servicios privados."""
import base64, hashlib, json, os, re, shutil, sqlite3, subprocess, tempfile, threading, time, wave
from pathlib import Path
from dataclasses import dataclass, replace
from urllib.parse import urlencode
import catalogo as cat
import etiquetas, fichas

CODECS={'MP3':'libmp3lame','M4A':'aac','Opus':'libopus','FLAC':'flac','WAV':'pcm_s16le'}
RATES=['128','192','256','320']
NOMBRES=['Artista - Título','Título - Artista','Título']
lock=threading.Lock()
lyrics_lock=threading.Lock()

@dataclass(frozen=True)
class Opciones:
    destino: Path
    formato: str='MP3'
    tasa: str='192'
    estilo: int=0
    numeros: bool=True
    letras: bool=False
    frecuencia: str='Original'

def ffmpeg():
    candidate=Path(__file__).absolute().parent/'ffmpeg.exe'
    if candidate.is_file():
        return str(candidate)
    path=shutil.which('ffmpeg')
    if path:
        return path
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except (ImportError,RuntimeError,OSError):
        return None

def limpiar(txt):
    s=re.sub(r'[\x00-\x1f\\/:*?"<>|]','_',txt).strip(' .')[:120].rstrip(' .')
    if re.fullmatch(r'(?i)(CON|PRN|AUX|NUL|COM\d|LPT\d)(\..*)?',s):
        s='_'+s
    return s or 'Sin nombre'

def nombre(t,o):
    a,b=t.artista,t.titulo
    base=[' - '.join(filter(None,pair)) for pair in ((a,b),(b,a),(b,))][o.estilo]
    return limpiar((f'{t.numero:02}. ' if o.numeros else '')+base)+'.'+o.formato.lower()

class Detenido(Exception):
    pass

def comprobar(stop):
    if stop.is_set():
        raise Detenido('Detenido')

def candidatos(t):
    from yt_dlp import YoutubeDL
    with YoutubeDL({'quiet':True,'no_warnings':True,'extract_flat':True,'socket_timeout':12,'retries':1,'extractor_retries':1}) as y:
        data=y.extract_info('ytsearch7:'+t.artista+' '+t.titulo+' audio',download=False)
    opciones=[]
    for v in data.get('entries',[]):
        if not v or not re.fullmatch('[A-Za-z0-9_-]{11}',v.get('id') or ''):
            continue
        valor=cat.puntuar(t,v)
        if valor>=0:
            opciones.append((valor,v['id']))
    return sorted(opciones,reverse=True)

def obtener(t,folder,stop,aviso):
    from yt_dlp import YoutubeDL
    aviso('Buscando coincidencias…')
    opciones=candidatos(t)
    if not opciones:
        raise ValueError('Sin coincidencia fiable de artista, título y duración.')
    def progreso(d):
        comprobar(stop)
        total=d.get('total_bytes') or d.get('total_bytes_estimate')
        if total and d['status']=='downloading':
            aviso(f"Descargando · {min(100,int(d.get('downloaded_bytes',0)*100/total))} %")
    for n,(_,video) in enumerate(opciones[:3]):
        comprobar(stop)
        aviso('Obteniendo audio…')
        ajustes={'quiet':True,'no_warnings':True,'noplaylist':True,'format':'bestaudio/best',
                 'outtmpl':str(folder/f'entrada{n}.%(ext)s'),'socket_timeout':15,'retries':1,
                 'extractor_retries':1,'progress_hooks':[progreso]}
        if shutil.which('node'):
            ajustes['js_runtimes']={'node':{}}
        try:
            with YoutubeDL(ajustes) as y:
                info=y.extract_info('https://www.youtube.com/watch?v='+video,download=True)
                ruta=Path(y.prepare_filename(info))
                if ruta.is_file() and ruta.stat().st_size and cat.puntuar(t,info)>=0:
                    return ruta,video,info
        except Detenido:
            raise
        except Exception as exc:
            comprobar(stop)
            mensaje=re.sub(r'\x1b\[[0-9;]*m','',str(exc))
            if '429' in mensaje or 'sign in' in mensaje.lower():
                raise RuntimeError('El proveedor limitó el acceso. Intenta más tarde.') from exc
            if n==min(3,len(opciones))-1:
                raise RuntimeError('No se pudo obtener el audio. '+mensaje[:160]) from exc
    raise ValueError('Se descartó la coincidencia al verificar la grabación.')

def convertir(origen,salida,o,stop):
    comprobar(stop)
    if origen.suffix.lower()=='.wav' and o.formato=='WAV' and o.frecuencia=='Original':
        with wave.open(str(origen),'rb') as src,wave.open(str(salida),'wb') as dst:
            dst.setparams(src.getparams())
            while bloque:=src.readframes(65536):
                comprobar(stop)
                dst.writeframesraw(bloque)
        return
    exe=ffmpeg()
    if not exe:
        raise RuntimeError('Falta FFmpeg. Ejecuta INSTALAR.cmd en la carpeta extraída.')
    args=[exe,'-nostdin','-v','error','-n','-protocol_whitelist','file,pipe','-i',str(origen),
          '-map','0:a:0','-vn','-map_metadata','-1','-c:a',CODECS[o.formato]]
    if o.formato in ('MP3','M4A','Opus'):
        args+=['-b:a',o.tasa+'k','-ac','2']
    if o.formato=='Opus':
        args+=['-ar','48000']
    elif o.frecuencia!='Original':
        args+=['-ar',o.frecuencia]
    with tempfile.TemporaryFile(dir=salida.parent) as log:
        proc=subprocess.Popen(args+[str(salida)],stderr=log,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        while proc.poll() is None:
            if stop.wait(.15):
                proc.kill()
                proc.wait()
                raise Detenido('Detenido')
        if proc.returncode:
            log.seek(0)
            raise ValueError('Conversión fallida. '+log.read(300).decode(errors='replace'))

def letra(t):
    q={'track_name':t.titulo,'artist_name':t.artista.split(',')[0]}
    if t.disco:
        q['album_name']=t.disco
    if t.segundos:
        q['duration']=round(t.segundos)
    with lyrics_lock:
        time.sleep(.35)
        info=json.loads(cat.leer('https://lrclib.net/api/get?'+urlencode(q)))
    if cat.palabras(info.get('trackName',''))==cat.palabras(t.titulo) and cat.palabras(q['artist_name'])<=cat.palabras(info.get('artistName','')):
        return info.get('plainLyrics') or ''
    return ''

def clave(t,o):
    fuente=(t.codigo,t.numero,o.formato,o.tasa,o.estilo,o.numeros,o.frecuencia,o.letras)
    if t.archivo:
        st=Path(t.archivo).stat()
        fuente+=(st.st_size,st.st_mtime_ns)
    return hashlib.sha256(repr(fuente).encode()).hexdigest()

def huella(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def registro(folder,k,fila=None):
    with lock:
        db=sqlite3.connect(folder/'.fael.sqlite')
        try:
            with db:
                db.execute('CREATE TABLE IF NOT EXISTS pistas (id TEXT PRIMARY KEY, nombre TEXT, hash TEXT, video TEXT)')
                if fila:
                    db.execute('INSERT OR REPLACE INTO pistas VALUES (?,?,?,?)',(k,*fila))
                return db.execute('SELECT nombre, hash FROM pistas WHERE id=?',(k,)).fetchone()
        finally:
            db.close()

def aviso_etiquetas(path,t,o,estado):
    valores,arte=etiquetas.leer(path)
    faltan=[]
    if not t.archivo:
        if not etiquetas.normalizar(arte):
            faltan.append('portada')
        if not valores.get('disco'):
            faltan.append('álbum')
        if not valores.get('anio'):
            faltan.append('año')
    if o.letras and not valores.get('letra'):
        faltan.append('letra')
    return estado+(' · sin '+', '.join(faltan) if faltan else '')

def completar_letra(t,o,anterior=''):
    if anterior or not (o.letras and t.artista):
        return anterior
    try:
        return letra(t)
    except Exception:
        return ''

def datos_de_origen(carpeta,k,t):
    """Consulta descriptiva del vídeo exacto guardado por 0.2, sin descargar medios."""
    with lock:
        db=sqlite3.connect(carpeta/'.fael.sqlite')
        try:
            fila=db.execute('SELECT video FROM pistas WHERE id=?',(k,)).fetchone()
        finally:
            db.close()
    if not fila or not re.fullmatch('[a-zA-Z0-9_-]{11}',fila[0] or ''):
        return t
    try:
        from yt_dlp import YoutubeDL
        opts={'noplaylist':True,'skip_download':True,'quiet':True,'no_warnings':True,
              'retries':0,'extractor_retries':0,'socket_timeout':10}
        if shutil.which('node'):
            opts['js_runtimes']={'node':{}}
        with YoutubeDL(opts) as yt:
            info=yt.extract_info('https://www.youtube.com/watch?v='+fila[0],download=False)
        if info.get('id')==fila[0] and cat.puntuar(t,info)>=0:
            t=fichas.completar(t,disco=fichas.texto(info.get('album')),
                               artista_album=fichas.texto(info.get('album_artist')),
                               genero=fichas.texto(info.get('genre')),anio=fichas.anio(info.get('release_year')))
    except Exception:
        pass
    return t

def actualizar(previo,k,original,t,o,stop,aviso):
    """Actualiza únicamente una salida registrada e intacta, sin volver a codificar audio."""
    valores,datos=etiquetas.leer(previo)
    existente=etiquetas.normalizar(datos)
    if t.archivo:
        t,jpg,letras=etiquetas.local(t)
    else:
        if existente and all(valores.get(x) for x in ('disco','anio','enlace_origen','titulo','artista')) and (not o.letras or valores.get('letra')):
            return previo,'Ya guardada'
        aviso('Recuperando datos…')
        t,jpg=fichas.recuperar(t,existente=existente,cancelar=lambda:comprobar(stop))
        if not (t.disco or valores.get('disco')):
            comprobar(stop)
            t=datos_de_origen(previo.parent,k,t)
        letras=''
    letras=completar_letra(t,o,valores.get('letra') or letras)
    comprobar(stop)
    with tempfile.TemporaryDirectory(dir=previo.parent,prefix='.fael-') as tmp:
        copia=Path(tmp)/('etiquetas'+previo.suffix)
        shutil.copyfile(previo,copia)
        editado=etiquetas.escribir(copia,t,jpg,letras,solo_faltantes=True)
        if editado:
            comprobacion=huella(copia)
            comprobar(stop)
            with lock:
                if previo.is_symlink() or huella(previo)!=original:
                    raise ValueError('El archivo cambió durante la revisión. Se conservó tu versión.')
                db=sqlite3.connect(previo.parent/'.fael.sqlite')
                try:
                    with db:
                        if db.execute('UPDATE pistas SET hash=? WHERE id=? AND hash=?',(comprobacion,k,original)).rowcount!=1:
                            raise ValueError('Registro modificado. Se conserva el original.')
                        os.replace(copia,previo)
                finally:
                    db.close()
    return previo,aviso_etiquetas(previo,t,o,'Actualizada' if editado else 'Ya guardada')

def procesar(t,o,stop,aviso):
    comprobar(stop)
    carpeta=o.destino.absolute()
    carpeta.mkdir(parents=True,exist_ok=True)
    k=clave(t,o)
    old=registro(carpeta,k)
    if old and Path(old[0]).name==old[0]:
        previo=carpeta/old[0]
        if previo.is_file() and not previo.is_symlink() and huella(previo)==old[1]:
            return actualizar(previo,k,old[1],t,o,stop,aviso)
    if not ffmpeg() and not (t.archivo.lower().endswith('.wav') and o.formato=='WAV' and o.frecuencia=='Original'):
        raise RuntimeError('Falta FFmpeg. Abre INSTALAR.cmd para instalar las dependencias.')
    with tempfile.TemporaryDirectory(dir=carpeta,prefix='.fael-') as tmp:
        folder=Path(tmp)
        if t.archivo:
            src,video=Path(t.archivo),''
            t,jpg,texto=etiquetas.local(t)
        else:
            src,video,*detalle=obtener(t,folder,stop,aviso)
            aviso('Buscando portada y álbum…')
            t,jpg=fichas.recuperar(t,detalle[0] if detalle else None,cancelar=lambda:comprobar(stop))
            texto=''
        aviso('Convirtiendo a '+o.formato+'…')
        salida=folder/('salida.'+o.formato.lower())
        convertir(src,salida,o,stop)
        comprobar(stop)
        aviso('Escribiendo etiquetas…')
        texto=completar_letra(t,o,texto)
        comprobar(stop)
        etiquetas.escribir(salida,t,jpg,texto)
        if not t.archivo:
            from mutagen import File
            if abs(File(salida).info.length-t.segundos)>min(13,max(5,t.segundos*.04+1)):
                raise ValueError('Duración inesperada del archivo descargado. Se descarta la copia.')
        huella_final=huella(salida)
        comprobar(stop)
        base=carpeta/nombre(t,o)
        with lock:
            for i in range(1,10000):
                dest=base if i==1 else base.with_stem(f'{base.stem} ({i})')
                try:
                    if os.name=='nt':
                        salida.rename(dest)
                    else:
                        os.link(salida,dest)
                    break
                except FileExistsError:
                    continue
            else:
                raise RuntimeError('Demasiados archivos con el mismo nombre.')
        registro(carpeta,k,(dest.name,huella_final,video))
        return dest,aviso_etiquetas(dest,t,o,'Guardada')
