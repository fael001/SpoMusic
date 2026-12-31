import json,os,sys,tempfile,threading,unittest,wave,time
from pathlib import Path
from dataclasses import replace
from unittest.mock import patch
os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
import catalogo as c
import motor as m
import fael
KEY='aB1234567890abcDEFGH12'
T=c.Cancion(KEY,'Río de luz','Son Local',205)
VIDEO={'title':'Son Local - Rio de Luz (Audio Oficial)','duration':206,'channel':'Son Local'}
def pagina(obj):
    return '<script type="application/json" id="__NEXT_DATA__">'+json.dumps({'props':{'pageProps':{'state':{'data':{'entity':obj}}}}})+'</script>'
def wav(p):
    with wave.open(str(p),'wb') as out:
        out.setparams((1,2,8000,8000,'NONE','NONE'))
        out.writeframes(bytes(16000))
class Catalogo(unittest.TestCase):
    def test_uri(self):
        self.assertEqual(c.enlace('spotify:track:'+KEY),('track',KEY))
    def test_enlace(self):
        self.assertEqual(c.enlace('https://open.spotify.com/intl-es/album/'+KEY+'?si=42'),('album',KEY))
    def test_dominio(self):
        with self.assertRaises(ValueError):c.enlace('https://open.spotify.com.ejemplo.com/track/'+KEY)
    def test_cancion(self):
        track={'name':T.titulo,'duration':205000,'artists':[{'name':T.artista}]}
        self.assertEqual(c.interpretar(pagina(track),'track',KEY)[1][0],T)
    def test_album(self):
        track={'title':T.titulo,'subtitle':T.artista,'uri':'spotify:track:'+KEY,'duration':205000}
        obj={'name':'Album','trackList':[track]}
        self.assertEqual(c.interpretar(pagina(obj),'album',KEY)[1][0].disco,'Album')
    def test_lista_incompleta(self):
        track={'title':T.titulo,'subtitle':T.artista,'uri':'spotify:track:'+KEY,'duration':205000}
        obj={'name':'Lista','trackList':[track]*100}
        self.assertIn('incompleta',c.interpretar(pagina(obj),'playlist',KEY)[2])
    def test_privado(self):
        with self.assertRaises(ValueError):c.interpretar('privado','playlist',KEY)
    def test_coincide(self):
        self.assertGreater(c.puntuar(T,VIDEO),90)
    def test_directo(self):
        self.assertLess(c.puntuar(T,dict(VIDEO,title='Río de luz en vivo')),0)
    def test_duracion(self):
        self.assertLess(c.puntuar(T,dict(VIDEO,duration=160)),0)
    def test_artista(self):
        self.assertLess(c.puntuar(replace(T,artista='Otros'),VIDEO),0)
    def test_nombres(self):
        self.assertEqual(m.limpiar('CON'),'_CON')
        self.assertEqual(m.limpiar('../Café:1'),'_Café_1')

class Local(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=Path.cwd())
        self.p=Path(self.tmp.name)
        self.src=self.p/'Grupo - Música.wav'
        wav(self.src)
        self.t=c.local(self.src)
        self.o=m.Opciones(self.p/'out','WAV')
        self.stop=threading.Event()
    def tearDown(self):
        self.tmp.cleanup()
    def run_one(self):
        return m.procesar(self.t,self.o,self.stop,lambda msg:None)
    def test_etiquetas(self):
        from mutagen.wave import WAVE
        old=m.huella(self.src)
        p,_=self.run_one()
        self.assertEqual(str(WAVE(p)['TIT2']),'Música')
        self.assertEqual(old,m.huella(self.src))
    def test_reanudar(self):
        p,_=self.run_one()
        self.assertEqual(self.run_one(),(p,'Ya guardada'))
    def test_colision(self):
        p,_=self.run_one()
        p.write_bytes(b'otro')
        alt,_=self.run_one()
        self.assertNotEqual(p,alt)
        self.assertEqual(p.read_bytes(),b'otro')
    def test_cancelar(self):
        self.stop.set()
        with self.assertRaises(m.Detenido):self.run_one()
    def test_extractor_con_fuente_simulada(self):
        # Simula solo el transporte. Ejecuta la conversión, etiquetas y registro.
        with patch('motor.ffmpeg',return_value='sin uso en WAV'),patch('motor.obtener',return_value=(self.src,'ejemplo')),patch('catalogo.importar',side_effect=ValueError),patch('catalogo.leer',side_effect=ValueError):
            p,_=m.procesar(replace(T,segundos=1),self.o,self.stop,print)
            self.assertTrue(p.exists())
    def test_ventana(self):
        app=fael.QApplication.instance() or fael.QApplication([])
        w=fael.Ventana(fael.QSettings(str(self.p/'test.ini'),fael.QSettings.Format.IniFormat))
        w.show()
        app.processEvents()
        w.ruta=self.o.destino
        w.fmt.setCurrentText('WAV')
        w.agregar(([('',self.t),('',T),('',T)],[]))
        self.assertEqual(len(w.datos),2)
        w.marcar(False)
        self.assertFalse(w.start.isEnabled())
        w.tabla.item(0,0).setCheckState(fael.Qt.CheckState.Checked)
        w.tabla.setCurrentCell(1,0)
        self.assertEqual(w.elegidas(),[0])
        w.iniciar()
        fin=time.monotonic()+5
        while w.pendientes and time.monotonic()<fin:
            app.processEvents()
            time.sleep(.01)
        self.assertEqual(w.bien,1)
        self.assertEqual(w.elegidas(),[])
        w.limpiar()
        self.assertTrue(w.rutas=={})
        w.close()
