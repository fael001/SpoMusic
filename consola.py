import argparse, json, shutil, sys, threading, subprocess
from pathlib import Path
from dataclasses import asdict,replace
import catalogo as cat
import motor as m

def main():
    parser=argparse.ArgumentParser(description='FAEL Audio · consola')
    parser.add_argument('accion',choices=['diagnostico','analizar','guardar'])
    parser.add_argument('entrada',nargs='?')
    parser.add_argument('--destino',type=Path,default=Path.home()/'Music'/'FAEL Audio')
    parser.add_argument('--formato',choices=m.CODECS,default='MP3')
    parser.add_argument('--kbps',choices=m.RATES,default='192')
    parser.add_argument('--letras',action='store_true')
    args=parser.parse_args()
    if args.accion=='diagnostico':
        import mutagen,yt_dlp
        from PyQt6.QtCore import QT_VERSION_STR
        exe=m.ffmpeg()
        print('Python',sys.version.split()[0],'Qt',QT_VERSION_STR,'Mutagen',mutagen.version_string,'yt-dlp',yt_dlp.version.__version__)
        print('Node',shutil.which('node') or 'No disponible. Algunas fuentes pueden requerirlo.')
        print('FFmpeg',exe or 'No disponible')
        if exe:
            return subprocess.run([exe,'-version'],stdout=subprocess.DEVNULL).returncode
        return 1
    if not args.entrada:
        parser.error('Indica un enlace o una ruta de archivo.')
    if args.entrada.startswith(('https://','spotify:')):
        grupo,tracks,aviso=cat.importar(args.entrada)
        if aviso:
            print(aviso,file=sys.stderr)
        if cat.enlace(args.entrada)[0]!='track':
            args.destino/=m.limpiar(grupo)
    else:
        tracks=[cat.local(args.entrada)]
    if args.accion=='analizar':
        print(json.dumps([asdict(t) for t in tracks],ensure_ascii=False,indent=2))
        return 0
    opt=m.Opciones(args.destino,args.formato,args.kbps,letras=args.letras)
    errores=0
    for t in tracks:
        try:
            path,estado=m.procesar(t,opt,threading.Event(),print)
            print(estado,path)
        except Exception as exc:
            print(t.titulo,exc,file=sys.stderr)
            errores+=1
    return int(errores>0)

if __name__=='__main__':
    try:
        sys.exit(main())
    except Exception as exc:
        print(str(exc),file=sys.stderr)
        sys.exit(2)
