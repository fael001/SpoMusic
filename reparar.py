"""Completar copias previas sin descargar ni convertir audio."""
from dataclasses import replace
from itertools import product
from pathlib import Path
import sqlite3,threading,re,shutil
import catalogo as cat
import motor
import etiquetas

def opciones(carpeta,fmt):
    for args in product(motor.RATES,range(3),(True,False),(False,True),('Original','44100','48000')):
        yield motor.Opciones(carpeta,fmt,*args)

def correspondencias(carpeta,pistas,filas):
    # La edición 0.2 guardaba una clave calculada a partir del id, posición y preferencias.
    indices={}
    for t in pistas:
        indices.setdefault((frozenset(cat.palabras(t.titulo)),frozenset(cat.palabras(t.artista))),[]).append(t)
    for k,nombre,h in filas:
        if Path(nombre).name!=nombre or ':' in nombre or not re.fullmatch('[0-9a-f]{64}',h):
            continue
        path=carpeta/nombre
        fmt=next((f for f in motor.CODECS if path.suffix.lower()=='.'+f.lower()),None)
        if not fmt or not path.is_file() or path.is_symlink() or motor.huella(path)!=h:
            continue
        try:
            campos,_=etiquetas.leer(path)
            n=campos.get('pista','').split('/')[0]
            tit=frozenset(cat.palabras(campos.get('titulo','')))
            art=frozenset(cat.palabras(campos.get('artista','')))
        except Exception:
            continue
        posibles=indices.get((tit,art),pistas)
        hallado=False
        for t in posibles:
            for pos in dict.fromkeys([t.numero,int(n) if n.isdigit() else t.numero]):
                anterior=replace(t,numero=pos)
                for o in opciones(carpeta,fmt):
                    if motor.clave(anterior,o)==k:
                        yield path,k,h,anterior,o
                        hallado=True
                        break
                if hallado:
                    break
            if hallado:
                break

def reparar(carpeta,tracks):
    dbfile=carpeta/'.fael.sqlite'
    if not dbfile.is_file() or dbfile.is_symlink():
        raise ValueError('No se encontró el registro .fael.sqlite en esa carpeta.')
    db=sqlite3.connect(dbfile)
    try:
        filas=db.execute('SELECT id,nombre,hash FROM pistas ORDER BY nombre').fetchall()
    finally:
        db.close()
    trabajos=list(correspondencias(carpeta,tracks,filas))
    if not trabajos:
        print('Ninguna copia intacta corresponde a ese enlace. No se cambió nada.')
        return
    print(f'{len(trabajos)} archivos verificados de {len(filas)} en el registro.')
    print('Se conservará una copia en Respaldo-etiquetas con extensión .bak.')
    if input('¿Completar los datos que faltan? [S/N] ').strip().casefold() not in ('s','si','sí'):
        return
    cancel=threading.Event()
    backup=carpeta/'Respaldo-etiquetas'
    backup.mkdir(exist_ok=True)
    if backup.is_symlink():
        raise ValueError('El respaldo no puede ser un enlace.')
    completas=0
    for path,k,h,t,o in trabajos:
        try:
            destino=backup/(h+'.bak')
            if not destino.exists():
                with path.open('rb') as src,destino.open('xb') as dst:
                    shutil.copyfileobj(src,dst)
            if destino.is_symlink() or motor.huella(destino)!=h:
                raise ValueError('Respaldo sin verificar. Se omite.')
            _,estado=motor.actualizar(path,k,h,t,o,cancel,lambda x:None)
            campos,arte=etiquetas.leer(path)
            completas+=int(bool(arte and campos.get('disco')))
            print(path.name,'—',estado,flush=True)
        except Exception as exc:
            print(path.name,'—',exc,flush=True)
    print(f'Con álbum y portada verificados: {completas} de {len(trabajos)}.')
    print('No se descargó ni se convirtió audio.')

def main():
    from PyQt6.QtWidgets import QApplication,QFileDialog
    from PyQt6.QtCore import QSettings
    print('FAEL Audio · Completar portadas y etiquetas de versiones anteriores')
    enlace=input('Pega el enlace original de la lista, álbum o canción de Spotify y pulsa Entrar. ').strip()
    titulo,pistas,nota=cat.importar(enlace)
    if nota:
        print(nota)
    app=QApplication([])
    root=Path(QSettings('FaelWTF','FAEL Audio Independiente').value('dir',str(Path.home()/'Music'/'FAEL Audio')))
    probable=root/motor.limpiar(titulo)
    ruta=QFileDialog.getExistingDirectory(None,'Elige la carpeta que contiene las canciones',str(probable if probable.is_dir() else root))
    if ruta:
        reparar(Path(ruta),pistas)

if __name__=='__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('Cancelado.')
    except Exception as exc:
        print('No se pudo completar el proceso.',exc)
