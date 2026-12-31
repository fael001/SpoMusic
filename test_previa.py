import os,tempfile,time,unittest
from unittest.mock import patch
os.environ["QT_QPA_PLATFORM"]="offscreen"
import fael
from catalogo import Cancion
from PyQt6.QtCore import QSettings,QByteArray,QBuffer,QIODevice
from PyQt6.QtGui import QPixmap,QColor
class TestPrevia(unittest.TestCase):
    def test_portada_automatica_cache_y_resultado_atrasado(self):
        app=fael.QApplication.instance() or fael.QApplication([])
        with tempfile.TemporaryDirectory() as d:
            w=fael.Ventana(QSettings(d+"/test.ini",QSettings.Format.IniFormat))
            p=QPixmap(64,64); p.fill(QColor("#b344ff"))
            b=QBuffer(); b.open(QIODevice.OpenModeFlag.WriteOnly); p.save(b,"PNG")
            data=bytes(b.data())
            key="aB1234567890abcDEFGH12"
            other="bB1234567890abcDEFGH12"
            t=Cancion(key,"Pista de prueba","Artista local",imagen="https://i.scdn.co/image/test")
            with patch.object(fael.cat,"importar",return_value=("Prueba",[t],"")) as meta, patch.object(fael.cat,"leer",return_value=data) as img:
                w.url.setText("https://open.spotify.com/track/"+key)
                end=time.monotonic()+4
                while ("track",key) not in w.previa_cache and time.monotonic()<end:
                    app.processEvents();time.sleep(.02)
                self.assertEqual(w.titulo.toolTip(),"Pista de prueba")
                self.assertEqual(w.artista.toolTip(),"Artista local")
                self.assertEqual(w.cover.pixmap().toImage().pixelColor(20,20).name(),"#b344ff")
                self.assertEqual(w.tabla.rowCount(),0)
                w.url.clear()
                w.url.setText("spotify:track:"+key)
                self.assertEqual(w.titulo.toolTip(),"Pista de prueba")
                self.assertEqual(meta.call_count,1)
                self.assertEqual(img.call_count,1)
                w.url.setText("spotify:track:"+other)
                w.mostrar_previa(("track",key),t,data)
                self.assertTrue(w.titulo.text().startswith("Cargando portada"))
                w.url.clear()
                self.assertIsNone(w.previa_clave)
                self.assertFalse(w.previa_timer.isActive())
                w.close()
if __name__=="__main__": unittest.main()
