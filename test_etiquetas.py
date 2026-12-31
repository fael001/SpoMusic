import sys,unittest,tempfile,threading,shutil,subprocess,json
from pathlib import Path
from unittest.mock import patch
from dataclasses import replace
from PyQt6.QtCore import QBuffer,QIODevice
from PyQt6.QtGui import QImage
from test_fael import T,wav,KEY
import catalogo as c, etiquetas as e, motor as m, fichas

def imagen(fmt):
    buf=QBuffer()
    buf.open(QIODevice.OpenModeFlag.WriteOnly)
    im=QImage(640,640,QImage.Format.Format_RGB32)
    im.fill(0xff336799)
    assert im.save(buf,fmt)
    return bytes(buf.data())

COMPLETA=replace(T,segundos=1,anio='2026',disco='Música de prueba',artista_album='Grupo de prueba',
                 genero='Tropical',compositor='Fael',copyright='Proyecto FAEL',isrc='COAAA2600001',
                 volumen='1/2',pista='3/10',enlace_origen='https://open.spotify.com/track/'+KEY,
                 comentario='Ensayo técnico')
class Datos(unittest.TestCase):
    def test_imagen(self):
        for f in ('JPEG','PNG','WEBP'):
            self.assertTrue(e.normalizar(imagen(f)).startswith(b'\xff\xd8\xff'))
        self.assertEqual(e.normalizar(b'\xff\xd8\xfferror'),b'')
    def test_cdn(self):
        u='https://image-cdn-ak.spotifycdn.com/image/abcd?x=1'
        obj={'visualIdentity':{'image':[{'url':'https://i.scdn.co/image/abc','width':60}]},
            'albumOfTrack':{'coverArt':{'sources':[{'url':u,'width':640}]}}}
        self.assertEqual(c.portada(obj),u)
        self.assertFalse(c.imagen_spotify('https://i.scdn.co.attacker.example/image/abc'))
    def test_recuperar(self):
        u='https://i.scdn.co/image/abc'
        def origen(url,*args):
            if 'oembed?' in url:
                return json.dumps({'thumbnail_url':u}).encode()
            if url==u:
                return imagen('PNG')
            if url.endswith(KEY) and '/embed/' not in url:
                return b'<script type="application/ld+json">{"@type":"MusicRecording","inAlbum":{"name":"Mi disco"},"datePublished":"2024-01-01"}</script>'
            raise ValueError('Sin ficha')
        with patch('catalogo.leer',side_effect=origen):
            t,cover=fichas.recuperar(T)
            self.assertEqual(t.disco,'Mi disco')
            self.assertEqual(t.anio,'2024')
            self.assertTrue(cover)
    def test_sin_red(self):
        with patch('catalogo.leer',side_effect=ValueError):
            t,img=fichas.recuperar(T,{'album':'Disco','release_year':2020})
            self.assertEqual((t.disco,t.anio,img),('Disco','2020',b''))

class Archivos(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=Path.cwd())
        self.p=Path(self.tmp.name)
        self.src=self.p/'original.wav'
        wav(self.src)
        self.jpg=e.normalizar(imagen('PNG'))
        self.stop=threading.Event()
    def tearDown(self):self.tmp.cleanup()
    def formato(self,fmt):
        o=m.Opciones(self.p,fmt)
        path=self.p/('salida.'+fmt.lower())
        m.convertir(self.src,path,o,self.stop)
        e.escribir(path,COMPLETA,self.jpg,'Letra de prueba')
        vals,pic=e.leer(path)
        self.assertEqual(pic,self.jpg)
        for k,*_ in e.CAMPOS:
            self.assertEqual(vals.get(k),'Letra de prueba' if k=='letra' else getattr(COMPLETA,k),k)
        if fmt!='WAV':
            self.assertIn(b'jpeg',subprocess.run([m.ffmpeg(),'-hide_banner','-i',str(path)],capture_output=True).stderr.lower())
        t2,caratula,letra=e.local(c.local(path))
        self.assertEqual(t2.disco,COMPLETA.disco)
        self.assertEqual(caratula,self.jpg)
        self.assertEqual(letra,'Letra de prueba')
    def test_mp3(self):self.formato('MP3')
    def test_flac(self):self.formato('FLAC')
    def test_opus(self):self.formato('Opus')
    def test_m4a(self):self.formato('M4A')
    def test_wav(self):self.formato('WAV')
    def test_local(self):
        e.escribir(self.src,COMPLETA,self.jpg,'Letra de prueba')
        out,_=m.procesar(c.local(self.src),m.Opciones(self.p/'dest','MP3'),self.stop,print)
        self.assertEqual(e.leer(out),e.leer(self.src))
    def test_reparar(self):
        t=replace(T,segundos=1)
        out=self.p/'tema.mp3'
        o=m.Opciones(self.p,'MP3')
        m.convertir(self.src,out,o,self.stop)
        e.escribir(out,t)
        m.registro(self.p,m.clave(t,o),(out.name,m.huella(out),'xyz'))
        def audio():
            return subprocess.check_output([m.ffmpeg(),'-v','error','-i',str(out),'-map','0:a:0','-c','copy','-f','hash','-'])
        antes=audio()
        with patch('motor.obtener',side_effect=AssertionError('No se debe descargar')),patch('fichas.recuperar',return_value=(COMPLETA,self.jpg)):
            self.assertEqual(m.procesar(t,o,self.stop,print),(out,'Actualizada'))
            self.assertEqual(m.procesar(t,o,self.stop,print),(out,'Ya guardada'))
        self.assertEqual(e.leer(out)[1],self.jpg)
        self.assertEqual(audio(),antes)
        self.assertEqual(len(list(self.p.glob('*.mp3'))),1)
    def test_error_al_reparar(self):
        out=self.p/'tema.wav'
        shutil.copyfile(self.src,out)
        o=m.Opciones(self.p,'WAV')
        antes=m.huella(out)
        m.registro(self.p,m.clave(T,o),(out.name,antes,'abc'))
        with patch('fichas.recuperar',return_value=(COMPLETA,self.jpg)),patch('etiquetas.escribir',side_effect=ValueError):
            with self.assertRaises(ValueError):
                m.procesar(T,o,self.stop,print)
        self.assertEqual(m.huella(out),antes)
        self.assertEqual(m.registro(self.p,m.clave(T,o))[1],antes)
