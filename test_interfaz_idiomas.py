import os,tempfile,time,unittest
from pathlib import Path
from unittest.mock import patch
os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
from PyQt6.QtCore import QSettings,QTimer,Qt
from PyQt6.QtWidgets import QApplication,QDialog,QPlainTextEdit,QComboBox,QPushButton,QCheckBox,QLabel
from PyQt6.QtGui import QFontMetrics
import fael
from idiomas import LANGS,tr
from actualizaciones import Release,VERSION
from catalogo import Cancion

class InterfazIdiomas(unittest.TestCase):
    def setUp(self):
        self.app=QApplication.instance() or QApplication([])
        self.tmp=tempfile.TemporaryDirectory()
        self.ini=str(Path(self.tmp.name)/'prefs.ini')
        self.cfg=QSettings(self.ini,QSettings.Format.IniFormat)
        self.cfg.setValue('fmt','WAV')
        self.cfg.setValue('freq','Original')
        self.cfg.setValue('estilo',fael.m.NOMBRES[0])
        self.w=fael.Ventana(self.cfg)
        self.w.show(); self.app.processEvents()
    def tearDown(self):
        self.w.close(); self.app.processEvents(); self.tmp.cleanup()
    def snap(self,name,w):
        dest=os.getenv('SPOMUSIC_QA_SCREENSHOTS')
        if dest:
            Path(dest).mkdir(parents=True,exist_ok=True)
            self.assertTrue(w.grab().save(str(Path(dest)/(name+'.png'))))
    def dialog(self,fn,verify):
        error=[]
        def action():
            dlg=self.app.activeModalWidget()
            try:
                self.assertIsInstance(dlg,QDialog)
                verify(dlg)
            except BaseException as exc: error.append(exc)
            finally:
                if dlg: dlg.reject()
        QTimer.singleShot(80,action)
        fn()
        if error: raise error[0]
    def test_all_languages_retranslate_real_window(self):
        w=self.w
        self.assertEqual(len(LANGS),8)
        with patch.object(w.pool,'submit'):
            pista=Cancion('id','Estado','Artista',1,archivo='example.wav')
            w.agregar(([('',pista)],[]))
        w.estado(0,'En cola')
        for code,_ in LANGS:
            with self.subTest(language=code):
                w.language.setCurrentIndex(w.language.findData(code)); self.app.processEvents()
                self.assertEqual(w.lang,code)
                self.assertEqual(w.tabla.horizontalHeaderItem(2).text(),tr('Estado',code))
                self.assertEqual(w.tabla.item(0,2).text(),tr('En cola',code))
                self.assertEqual(w.tabla.item(0,0).text(),'Estado')
                self.assertEqual(w.tabla.item(0,1).text(),'Artista')
                self.assertEqual(w.fmt.currentText(),'WAV')
                self.assertFalse(w.logo.pixmap().isNull())
                self.assertFalse(w.cover.pixmap().isNull())
                self.assertEqual(w.info.text(),tr(w.info.property('ui_source'),code))
                for b in w.findChildren(QPushButton):
                    if b.isVisible() and self.app.platformName()!='offscreen': self.assertGreaterEqual(b.width(),QFontMetrics(b.font()).horizontalAdvance(b.text()))
                self.snap(code+'-inicio',w)
                def settings(dlg):
                    self.assertEqual(dlg.windowTitle(),tr('Ajustes de SpoMusic',code))
                    combos=dlg.findChildren(QComboBox)
                    self.assertEqual(combos[0].currentData(),fael.m.NOMBRES[0])
                    self.assertEqual(combos[1].currentData(),'Original')
                    self.assertIn(tr('Comprobar al iniciar',code),[x.text() for x in dlg.findChildren(QCheckBox)])
                    self.assertIn(tr('Buscar actualizaciones',code),[b.text() for b in dlg.findChildren(QPushButton)])
                    self.snap(code+'-ajustes',dlg)
                self.dialog(w.configurar,settings)
                w.available_update=Release('0.2.1.7','<img src=test>\nNotas de prueba','https://github.com/fael001/SpoMusic/releases/tag/v0.2.1.7')
                def update(dlg):
                    self.assertEqual(dlg.windowTitle(),tr('Nueva versión disponible',code))
                    notes=dlg.findChild(QPlainTextEdit)
                    self.assertTrue(notes.isReadOnly())
                    self.assertEqual(notes.toPlainText(),'<img src=test>\nNotas de prueba')
                    self.assertIn(tr('Abrir publicación oficial',code),[b.text() for b in dlg.findChildren(QPushButton)])
                    self.snap(code+'-actualizacion',dlg)
                self.dialog(w.mostrar_actualizacion,update)
        w.cfg.sync()
        self.assertEqual(QSettings(self.ini,QSettings.Format.IniFormat).value('idioma'),LANGS[-1][0])
    def test_advertencia_y_comprobacion_manual(self):
        w=self.w
        for code,_ in LANGS:
            w.language.setCurrentIndex(w.language.findData(code))
            w.resultado_actualizacion(None,True,False)
            w.resultado_actualizacion(None,True,True)
            self.assertEqual(w.info.text(),tr('No se pudo comprobar la actualización.',code))
            w.resultado_actualizacion(None,None,True)
            self.assertEqual(w.info.text(),tr('No hay actualizaciones disponibles.',code))
        w.resultado_actualizacion(Release('0.2.1.7','notes','https://github.com/fael001/SpoMusic/releases/tag/v0.2.1.7'),None,False)
        self.assertTrue(w.update_bar.isVisible())
    def test_preferencia_reapertura_y_auto_inactivo(self):
        w=self.w
        w.language.setCurrentIndex(w.language.findData('ja'))
        w.cfg.setValue('actualizaciones_auto',False)
        w.cfg.sync()
        with patch.object(w.update_pool,'submit') as submit:
            w.buscar_actualizacion(False)
            submit.assert_not_called()
        previous=w.info.text()
        w.resultado_actualizacion(None,True,False)
        self.assertEqual(w.info.text(),previous)
        w.close()
        self.w=fael.Ventana(QSettings(self.ini,QSettings.Format.IniFormat))
        self.assertEqual(self.w.lang,'ja')
        self.assertFalse(self.w.cfg.value('actualizaciones_auto',True,type=bool))
        self.w.resultado_actualizacion(Release('0.2.1.9','notes','https://github.com/fael001/SpoMusic/releases/tag/v0.2.1.9'),None,False)
        self.w.resultado_actualizacion(None,None,True)
        self.assertIsNone(self.w.available_update)
        self.assertTrue(self.w.update_bar.isHidden())
    def test_actualizacion_no_bloquea_interfaz(self):
        w=self.w
        with patch.object(fael.updates,'consultar',return_value=None):
            w.buscar_actualizacion(True)
            limit=time.monotonic()+3
            while w.checking_update and time.monotonic()<limit:
                self.app.processEvents(); time.sleep(.01)
            self.assertFalse(w.checking_update)
            self.assertEqual(w.info.text(),tr('No hay actualizaciones disponibles.',w.lang))

if __name__=='__main__': unittest.main()
