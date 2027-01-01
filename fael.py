"""FAEL Audio para Windows. Interfaz y cola de trabajos."""
import os, sys, threading, json, html
from dataclasses import replace
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlencode
from PyQt6.QtCore import Qt, QObject, pyqtSignal, QUrl, QSize, QSettings, QTimer, QPropertyAnimation, QEasingCurve, QTranslator, QLibraryInfo
from PyQt6.QtGui import QIcon,QDesktopServices,QColor,QPainter,QPen,QLinearGradient,QFont,QPixmap,QImage
from PyQt6.QtWidgets import (QApplication,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QLineEdit,
    QTableWidget,QTableWidgetItem,QHeaderView,QAbstractItemView,QFileDialog,QComboBox,QCheckBox,QProgressBar,
    QDialog,QFormLayout,QMessageBox,QFrame,QGraphicsOpacityEffect,QPlainTextEdit)
import catalogo as cat
import motor as m
from idiomas import tr, LANGS
import actualizaciones as updates

CSS=''' 
QWidget {font-family:"Segoe UI Variable","Segoe UI";font-size:13px;color:#f4f2f8}
QWidget#root,QDialog {background:qlineargradient(x1:0,y1:0,x2:1,y2:1, stop:0 #111116, stop:0.52 #17151e, stop:1 #111116)}
QFrame#card {background:#1d1c24;border:1px solid #38323f;border-radius:17px}
QLabel {background:transparent}
QLabel#brand {font-size:29px;font-weight:700;letter-spacing:-1px}
QLabel#sub {font-size:12px;color:#b3acbc}
QLabel#title {font-size:18px;font-weight:650;color:#f3f0fb}
QLabel#cap {font-size:11px;font-weight:700;letter-spacing:1.5px;color:#b894ff}
QLabel#status {background:#201d2a;border:1px solid #3c3350;border-radius:10px;color:#d4cce4;padding:7px 12px;font-size:12px}
QLabel#empty {color:#ada4bc;font-size:13px;background:transparent}
QPushButton,QComboBox,QLineEdit {background:#25232e;border:1px solid #423b50;border-radius:9px;padding:10px 12px;min-height:16px}
QPushButton {font-weight:600}
QPushButton:hover,QComboBox:hover {background:#342b48;border-color:#8760d7}
QPushButton:pressed {background:#49316e}
QPushButton:disabled {color:#777080;background:#25222e;border-color:#373240}
QPushButton#main {background:#7844da;color:#fff;border:1px solid #9863f0;padding:11px 20px;border-radius:11px;font-weight:700}
QPushButton#main:hover {background:#8e57f0;border-color:#bc92ff}
QPushButton#main:pressed {background:#6133bb}
QPushButton#main:disabled {background:#383044;color:#a79ab6;border-color:#453a56}
QLineEdit {background:#17161e;selection-background-color:#7844da;placeholder-text-color:#82798f}
QLineEdit:focus {border:1px solid #a47cf2}
QComboBox QAbstractItemView {background:#25212e;color:#f5f2fa;border:1px solid #534662;selection-background-color:#51317f}
QTableWidget {background:#191820;alternate-background-color:#201e29;border:1px solid #332e3e;border-radius:10px;outline:none;gridline-color:transparent;selection-background-color:#463467}
QTableWidget::item {padding:7px;border-bottom:1px solid #302b3b}
QTableWidget::item:hover {background:#2e263f}
QTableWidget::item:selected {color:#fff;background:#463467}
QHeaderView::section {background:#25222e;color:#b7a8ce;font-size:11px;font-weight:700;padding:10px 6px;border:none;border-bottom:1px solid #3c344a}
QTableCornerButton::section {background:#25222e;border:none}
QProgressBar {border:none;border-radius:4px;background:#3b3348;max-height:8px}
QProgressBar::chunk {border-radius:4px;background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #7750dd,stop:1 #bf85ff)}
QScrollBar:vertical {width:10px;background:#1a1822}
QScrollBar::handle:vertical {background:#554665;min-height:28px;border-radius:5px}
QScrollBar::add-line:vertical,QScrollBar::sub-line:vertical {height:0}
QPlainTextEdit {background:#191820;color:#f4f2f8;border:1px solid #423b50;border-radius:9px;padding:8px;selection-background-color:#7844da}
QToolTip {background:#211a2e;color:#f4f0ff;border:1px solid #8059c4;padding:7px}
'''
def safe_tip(txt):
    txt=str(txt)
    return '<qt>'+html.escape(txt).replace('\n','<br>')+'</qt>' if any(c in txt for c in '<>&') else txt

def label(txt,style=''):
    w=QLabel(txt)
    w.setTextFormat(Qt.TextFormat.PlainText)
    w.setObjectName(style)
    return w

def button(txt,callback,main=False):
    b=QPushButton(txt)
    b.setObjectName('main' if main else '')
    b.clicked.connect(callback)
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    return b

def box(parent,vertical=False,gap=10):
    layout=QVBoxLayout() if vertical else QHBoxLayout()
    layout.setSpacing(gap)
    parent.addLayout(layout)
    return layout

def card(layout,stretch=0):
    w=QFrame()
    w.setObjectName('card')
    layout.addWidget(w,stretch)
    b=QVBoxLayout(w)
    b.setContentsMargins(22,20,22,20)
    b.setSpacing(13)
    return b

def combo(values,value):
    c=QComboBox()
    c.addItems(values)
    c.setCurrentText(value)
    return c

def disco():
    import math
    pix=QPixmap(460,360)
    pix.fill(Qt.GlobalColor.transparent)
    p=QPainter(pix)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    g=QLinearGradient(0,0,420,360)
    g.setColorAt(0,QColor('#526e98'))
    g.setColorAt(1,QColor('#1e2c47'))
    p.setBrush(g)
    p.setPen(Qt.PenStyle.NoPen)
    p.drawRoundedRect(0,0,460,360,32,32)
    p.setBrush(QColor('#101724'))
    p.drawEllipse(80,30,300,300)
    p.setBrush(Qt.BrushStyle.NoBrush)
    for radius in range(69,147,7):
        p.setPen(QPen(QColor('#2d3c55'),2))
        p.drawEllipse(230-radius,180-radius,2*radius,2*radius)
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QColor('#aacbff'))
    p.drawEllipse(168,118,124,124)
    p.setBrush(QColor('#1b2a43'))
    p.drawEllipse(217,167,26,26)
    for x in range(20,455,9):
        if abs(x-230)>135:
            h=int(5+abs(math.sin(x*.047)*math.sin(x*.13))*48)
            p.setPen(QPen(QColor('#c4dcff'),4,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap))
            p.drawLine(x,180-h,x,180+h)
    p.end()
    return pix

def marca_integrada(ruta):
    # Render the existing wordmark as a foreground UI layer.
    source=QImage(str(ruta)).convertToFormat(QImage.Format.Format_ARGB32)
    for y in range(source.height()):
        for x in range(source.width()):
            c=source.pixelColor(x,y)
            maximo=max(c.red(),c.green(),c.blue())
            a=max(0,min(255,round((maximo-34)*255/57)))
            if a<255:
                c.setAlpha(min(c.alpha(),a))
                source.setPixelColor(x,y,c)
    return QPixmap.fromImage(source)

def miniatura_publica(tipo,ident):
    # Official Spotify oEmbed metadata/thumbnail only; no audio.
    cat.enlace(f'https://open.spotify.com/{tipo}/{ident}')
    pagina='https://open.spotify.com/oembed?'+urlencode({'url':f'https://open.spotify.com/{tipo}/{ident}'})
    ficha=json.loads(cat.leer(pagina,250000))
    imagen=ficha.get('thumbnail_url') or ''
    return str(ficha.get('title') or ''),imagen if cat.imagen_spotify(imagen) else ''

class Eventos(QObject):
    lote=pyqtSignal(object)
    estado=pyqtSignal(int,str)
    fin=pyqtSignal(int,object)
    arte=pyqtSignal(str,bytes)
    previa=pyqtSignal(object,object,object)
    actualizacion=pyqtSignal(object,object,bool)

class Ventana(QWidget):
    def __init__(self,config=None):
        super().__init__()
        self.setObjectName('root')
        self.setWindowTitle('SpoMusic '+updates.VERSION)
        self.art=Path(__file__).resolve().parent/'art'
        self.setWindowIcon(QIcon(str(self.art/'SpoMusic.ico')))
        self.setStyleSheet(CSS)
        self.resize(1160,735)
        self.setMinimumSize(980,650)
        self.cfg=config or QSettings('FaelWTF','SpoMusic Visual')
        if config is None:
            old=QSettings('FaelWTF','FAEL Audio Independiente')
            for key in ('dir','fmt','kbps','estilo','freq','num','letras'):
                if not self.cfg.contains(key) and old.contains(key):
                    self.cfg.setValue(key,old.value(key))
        self.lang=self.cfg.value('idioma','es')
        if self.lang not in dict(LANGS): self.lang='es'
        self.qt_translator=QTranslator(self)
        self.instalar_traduccion_qt()
        self.update_pool=ThreadPoolExecutor(1)
        self.checking_update=False
        self.available_update=None
        self.ruta=Path(self.cfg.value('dir',str(Path.home()/'Music'/'FAEL Audio')))
        self.datos=[]
        self.rutas={}
        self.pendientes=0
        self.cargando=False
        self.parar=threading.Event()
        self.pool=ThreadPoolExecutor(3)
        self.s=Eventos()
        self.s.lote.connect(self.agregar)
        self.s.estado.connect(self.estado)
        self.s.fin.connect(self.fin)
        self.s.arte.connect(self.arte)
        self.s.actualizacion.connect(self.resultado_actualizacion)
        self.actual=''
        self.arte_cache={}
        self.previa_clave=None
        self.previa_cache={}
        self.previa_pool=ThreadPoolExecutor(2)
        self.previa_timer=QTimer(self)
        self.previa_timer.setSingleShot(True)
        self.previa_timer.setInterval(280)
        self.previa_timer.timeout.connect(self.consultar_previa)
        self.s.previa.connect(self.mostrar_previa)
        self.placeholder=QPixmap(str(self.art/'image(20261226-230001).png'))
        if self.placeholder.isNull(): self.placeholder=disco()
        root=QVBoxLayout(self)
        root.setContentsMargins(25,18,25,20)
        root.setSpacing(15)
        top=box(root)
        self.logo=self.l('')
        mark=marca_integrada(self.art/'word.png')
        self.logo.setPixmap(mark.scaled(216,78,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation))
        self.ui_tip(self.logo,'SpoMusic · Identidad visual')
        brand=box(top,True,2)
        brand.addWidget(self.logo)
        brand.addWidget(self.l('FAELWTF  /  '+updates.VERSION,'cap'))
        top.addStretch()
        self.language=QComboBox()
        for code,name in LANGS: self.language.addItem(name,code)
        self.language.setCurrentIndex(self.language.findData(self.lang))
        self.ui_tip(self.language,'Idioma')
        self.language.currentIndexChanged.connect(self.cambiar_idioma)
        top.addWidget(self.language)
        self.files=self.b('＋  Archivos locales',self.archivos)
        self.ajustes=self.b('⚙  Ajustes',self.configurar)
        top.addWidget(self.files)
        top.addWidget(self.ajustes)
        main=box(root,False,16)
        left=card(main,1)
        left.addWidget(self.l('01  /  BIBLIOTECA','cap'))
        left.addWidget(self.l('Importar desde Spotify','title'))
        link=box(left)
        self.url=QLineEdit()
        self.url.setClearButtonEnabled(True)
        self.url.setProperty('ui_placeholder','Pega un enlace de canción, álbum o playlist')
        self.url.setPlaceholderText(self.t('Pega un enlace de canción, álbum o playlist'))
        self.url.returnPressed.connect(self.analizar)
        self.url.textChanged.connect(self.preparar_previa)
        link.addWidget(self.url,1)
        self.go=self.b('Analizar',self.analizar,True)
        link.addWidget(self.go)
        line=box(left)
        self.cuenta=self.l('Cola vacía','cap')
        line.addWidget(self.cuenta)
        line.addStretch()
        self.todos=self.b('Todas',lambda:self.marcar(True))
        self.ninguna=self.b('Ninguna',lambda:self.marcar(False))
        self.clear=self.b('Limpiar',self.limpiar)
        for b in (self.todos,self.ninguna,self.clear):
            b.setStyleSheet('font-size:12px;padding:5px 9px')
            line.addWidget(b)
        self.tabla=QTableWidget(0,3)
        self.traducir_cabeceras()
        self.tabla.verticalHeader().hide()
        self.tabla.verticalHeader().setDefaultSectionSize(47)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.setShowGrid(False)
        self.tabla.setAlternatingRowColors(True)
        h=self.tabla.horizontalHeader()
        h.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        h.setSectionResizeMode(0,QHeaderView.ResizeMode.Stretch)
        self.tabla.setColumnWidth(1,170)
        self.tabla.setColumnWidth(2,155)
        self.tabla.currentCellChanged.connect(self.ver)
        self.tabla.itemChanged.connect(self.contar)
        self.tabla.cellDoubleClicked.connect(self.abrir)
        left.addWidget(self.tabla,1)
        self.vacio=self.l('Selecciona un enlace o un archivo de tu equipo.\nAquí aparecerán las canciones que puedes guardar.','empty')
        self.vacio.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.vacio.setParent(self.tabla.viewport())
        self.vacio.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.tabla.viewport().installEventFilter(self)
        out=box(left)
        self.folder=self.b('Destino',self.carpeta)
        out.addWidget(self.folder)
        self.dest=self.l('','sub')
        self.dest.setMinimumWidth(1)
        out.addWidget(self.dest,1)
        out.addWidget(self.b('Abrir carpeta',self.abrir_carpeta))
        right=card(main)
        right.parentWidget().setFixedWidth(318)
        right.addWidget(self.l('02  /  VISTA PREVIA','cap'))
        self.cover=self.l('')
        self.cover.setFixedSize(272,210)
        self._cover_opacity=QGraphicsOpacityEffect(self.cover)
        self._cover_opacity.setOpacity(1.0)
        self.cover.setGraphicsEffect(self._cover_opacity)
        self._cover_anim=QPropertyAnimation(self._cover_opacity,b'opacity',self)
        self._cover_anim.setDuration(220)
        self._cover_anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.cover.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.cover.setPixmap(self.placeholder.scaled(272,210,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation))
        right.addWidget(self.cover)
        self.titulo=self.l('Sin selección','title')
        self.artista=self.l('Elige una canción de la cola','sub')
        for l in (self.titulo,self.artista):
            l.setFixedWidth(272)
            l.setWordWrap(True)
            right.addWidget(l)
        right.addStretch()
        right.addWidget(self.l('FORMATO DE SALIDA','cap'))
        choices=box(right)
        self.fmt=combo(list(m.CODECS),self.cfg.value('fmt','MP3'))
        self.kbps=combo([x+' kbps' for x in m.RATES],self.cfg.value('kbps','192 kbps'))
        self.fmt.currentTextChanged.connect(self.formato)
        choices.addWidget(self.fmt,1)
        choices.addWidget(self.kbps)
        self.formato()
        self.progreso=QProgressBar()
        self.progreso.setTextVisible(False)
        self.progreso.setRange(0,1)
        self.progreso.setValue(0)
        right.addWidget(self.progreso)
        self.start=self.b('Guardar',self.iniciar,True)
        right.addWidget(self.start)
        self.info=self.l('Listo. Usa archivos y fuentes con permiso de descarga.','sub')
        self.info.setObjectName('status')
        self.info.setWordWrap(True)
        self.info.setMinimumHeight(42)
        root.addWidget(self.info)
        self.update_bar=QFrame()
        row=QHBoxLayout(self.update_bar)
        row.setContentsMargins(0,0,0,0)
        self.actualizacion_aviso=self.l('Nueva versión disponible','sub')
        row.addWidget(self.actualizacion_aviso,1)
        row.addWidget(self.b('Ver cambios',self.mostrar_actualizacion))
        row.addWidget(self.b('Cerrar',self.update_bar.hide))
        root.addWidget(self.update_bar)
        self.update_bar.hide()
        self.actualizar_destino()
        self.contar()
        if config is None and self.cfg.value('actualizaciones_auto',True,type=bool):
            self.update_timer=QTimer(self)
            self.update_timer.setSingleShot(True)
            self.update_timer.timeout.connect(lambda:self.buscar_actualizacion(False))
            self.update_timer.start(1400)
    def t(self,text):
        return tr(text,self.lang)
    def l(self,text,style=''):
        w=label(self.t(text),style)
        if text: w.setProperty('ui_source',text)
        return w
    def b(self,text,callback,main=False):
        w=button(self.t(text),callback,main)
        if text: w.setProperty('ui_source',text)
        return w
    def ui_text(self,w,text):
        w.setProperty('ui_source',text)
        w.setText(self.t(text))
    def ui_tip(self,w,text):
        w.setProperty('ui_tip',text)
        w.setToolTip(safe_tip(self.t(text)))
    def traducir_cabeceras(self):
        self.tabla.setHorizontalHeaderLabels([self.t(x) for x in ('  Canción','Artista','Estado')])
    def instalar_traduccion_qt(self):
        app=QApplication.instance()
        app.removeTranslator(self.qt_translator)
        suffix={'es':'es','en':'en','pt-BR':'pt_BR','fr':'fr','ru':'ru','zh-CN':'zh_CN','zh-TW':'zh_TW','ja':'ja'}.get(self.lang,self.lang)
        path=QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)
        if self.qt_translator.load('qtbase_'+suffix,path):
            app.installTranslator(self.qt_translator)
    def cambiar_idioma(self,index):
        lang=self.language.itemData(index)
        if lang not in dict(LANGS) or lang==self.lang: return
        self.lang=lang
        self.cfg.setValue('idioma',lang)
        self.cfg.sync()
        self.instalar_traduccion_qt()
        for w in self.findChildren(QWidget):
            source=w.property('ui_source')
            if source is not None and hasattr(w,'setText'): w.setText(self.t(source))
            tip=w.property('ui_tip')
            if tip is not None: w.setToolTip(safe_tip(self.t(tip)))
            placeholder=w.property('ui_placeholder')
            if placeholder is not None: w.setPlaceholderText(self.t(placeholder))
        self.traducir_cabeceras()
        for i in range(self.tabla.rowCount()):
            item=self.tabla.item(i,2)
            if item is not None: self.estado(i,item.data(Qt.ItemDataRole.UserRole) or '')
        self.contar()
    def eventFilter(self,obj,e):
        if hasattr(self,'vacio') and obj==self.tabla.viewport() and e.type()==e.Type.Resize:
            self.vacio.setGeometry(obj.rect())
        return super().eventFilter(obj,e)
    def formato(self):
        self.kbps.setEnabled(not self.pendientes and self.fmt.currentText() not in ('FLAC','WAV'))
    def actualizar_destino(self):
        self.dest.setToolTip(safe_tip(str(self.ruta)))
        self.dest.setProperty('ui_source',None)
        self.dest.setText(self.dest.fontMetrics().elidedText(str(self.ruta),Qt.TextElideMode.ElideMiddle,295))
    def carpeta(self):
        d=QFileDialog.getExistingDirectory(self,self.t('Carpeta de destino'),str(self.ruta),QFileDialog.Option.DontUseNativeDialog)
        if d:
            self.ruta=Path(d)
            self.cfg.setValue('dir',d)
            self.actualizar_destino()
    def abrir_carpeta(self):
        try:
            self.ruta.mkdir(exist_ok=True,parents=True)
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.ruta)))
        except OSError as exc:
            self.ui_text(self.info,'Error · '+str(exc))
    def configurar(self):
        dlg=QDialog(self)
        dlg.setWindowTitle(self.t('Ajustes de SpoMusic'))
        dlg.setMinimumWidth(460)
        form=QFormLayout(dlg)
        form.setSpacing(16)
        estilo=QComboBox()
        for value in m.NOMBRES: estilo.addItem(self.t(value),value)
        estilo.setCurrentIndex(max(0,estilo.findData(self.cfg.value('estilo',m.NOMBRES[0]))))
        freq=QComboBox()
        for value in ('Original','44100','48000'): freq.addItem(self.t(value),value)
        freq.setCurrentIndex(max(0,freq.findData(self.cfg.value('freq','Original'))))
        num=QCheckBox(self.t('Numerar las pistas'))
        num.setChecked(self.cfg.value('num',True,type=bool))
        letras=QCheckBox(self.t('Buscar letras en LRCLIB'))
        letras.setChecked(self.cfg.value('letras',False,type=bool))
        form.addRow(self.t('Nombre'),estilo)
        form.addRow(self.t('Frecuencia en Hz'),freq)
        form.addRow(num)
        form.addRow(letras)
        automatic=QCheckBox(self.t('Comprobar al iniciar'))
        automatic.setChecked(self.cfg.value('actualizaciones_auto',True,type=bool))
        form.addRow(automatic)
        manual=self.b('Buscar actualizaciones',lambda:self.buscar_actualizacion(True))
        form.addRow(manual)
        update_status=self.l('','sub')
        update_status.setWordWrap(True)
        form.addRow(update_status)
        self.settings_update_status=update_status
        help=self.l('Las letras son opcionales. Si activas esta opción se envían el título, artista, álbum y duración a LRCLIB. Opus usa 48 kHz.','sub')
        help.setWordWrap(True)
        form.addRow(help)
        buttons=QHBoxLayout()
        buttons.addWidget(self.b('Cancelar',dlg.reject))
        buttons.addWidget(self.b('Guardar',dlg.accept,True))
        form.addRow(buttons)
        result=dlg.exec()
        self.settings_update_status=None
        if result:
            for k,v in [('estilo',estilo.currentData()),('freq',freq.currentData()),('num',num.isChecked()),('letras',letras.isChecked()),('actualizaciones_auto',automatic.isChecked())]:
                self.cfg.setValue(k,v)
            self.cfg.sync()
    def buscar_actualizacion(self,manual=True):
        if not manual and not self.cfg.value('actualizaciones_auto',True,type=bool): return
        if self.checking_update:
            if manual: self.ui_text(self.info,'Buscando actualizaciones…')
            self.manual_update=self.manual_update or manual
            return
        self.checking_update=True
        self.manual_update=manual
        if manual: self.ui_text(self.info,'Buscando actualizaciones…')
        def job():
            try:
                result=updates.consultar()
                self.s.actualizacion.emit(result,None,manual)
            except Exception:
                try: self.s.actualizacion.emit(None,True,manual)
                except RuntimeError: pass
        self.update_pool.submit(job)
    def update_status(self,text):
        self.ui_text(self.info,text)
        w=getattr(self,'settings_update_status',None)
        if w is not None: self.ui_text(w,text)
    def resultado_actualizacion(self,result,error,manual):
        self.checking_update=False
        manual=manual or getattr(self,'manual_update',False)
        if error:
            if manual: self.update_status('No se pudo comprobar la actualización.')
            return
        if result is None:
            self.available_update=None
            self.update_bar.hide()
            if manual: self.update_status('No hay actualizaciones disponibles.')
            return
        self.available_update=result
        if manual: self.update_status('Nueva versión disponible')
        self.update_bar.show()
        if manual: self.mostrar_actualizacion()
    def mostrar_actualizacion(self):
        rel=self.available_update
        if rel is None: return
        dlg=QDialog(self)
        dlg.setWindowTitle(self.t('Nueva versión disponible'))
        dlg.resize(560,440)
        layout=QVBoxLayout(dlg)
        layout.addWidget(label(self.t('Versión actual: {current}\nNueva versión: {version}').format(current=updates.VERSION,version=rel.version),'title'))
        layout.addWidget(self.l('Cambios de la versión','cap'))
        notes=QPlainTextEdit()
        notes.setReadOnly(True)
        notes.setPlainText(rel.notas or self.t('No hay notas de la versión.'))
        layout.addWidget(notes,1)
        buttons=box(layout)
        buttons.addWidget(self.b('Cerrar',dlg.reject))
        buttons.addWidget(self.b('Abrir publicación oficial',lambda:QDesktopServices.openUrl(QUrl(rel.url)),True))
        dlg.exec()
    def preparar_previa(self, texto):
        self.previa_timer.stop()
        if self.cargando or self.pendientes:
            return
        try:
            clave=cat.enlace(texto.strip().split()[0])
        except (ValueError,IndexError):
            if self.previa_clave is not None:
                self.ver(self.tabla.currentRow())
            return
        if clave==self.previa_clave:
            return
        self.previa_clave=clave
        self.actual=''
        self.cover.setPixmap(self.placeholder.scaled(272,210,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation))
        self.ui_text(self.titulo,'Cargando portada…')
        self.ui_text(self.artista,'Consultando ficha pública')
        if clave in self.previa_cache:
            pista,datos=self.previa_cache[clave]
            self.mostrar_previa(clave,pista,datos)
        else:
            self.previa_timer.start()

    def consultar_previa(self):
        clave=self.previa_clave
        if clave is None:
            return
        tipo,ident=clave
        def tarea():
            try:
                _,pistas,_=cat.importar(f'https://open.spotify.com/{tipo}/{ident}')
                pista=pistas[0]
                self.s.previa.emit(clave,pista,None)
                imagen=pista.imagen
                if not cat.imagen_spotify(imagen):
                    _,imagen=miniatura_publica(tipo,ident)
                    if imagen:
                        pista=replace(pista,imagen=imagen)
                datos=cat.leer(imagen,4_000_000) if cat.imagen_spotify(imagen) else b''
                self.s.previa.emit(clave,pista,datos)
            except Exception:
                try:
                    titulo,imagen=miniatura_publica(tipo,ident)
                    if imagen:
                        pista=cat.Cancion(ident,titulo,'Spotify',imagen=imagen)
                        self.s.previa.emit(clave,pista,cat.leer(imagen,4_000_000))
                        return
                except Exception:
                    pass
                self.s.previa.emit(clave,None,None)
        self.previa_pool.submit(tarea)

    def mostrar_previa(self,clave,pista,datos):
        if pista is not None and datos is not None:
            if len(self.previa_cache)>=25 and clave not in self.previa_cache:
                self.previa_cache.pop(next(iter(self.previa_cache)))
            self.previa_cache[clave]=(pista,datos)
            if datos and pista.imagen:
                if len(self.arte_cache)>=25 and pista.imagen not in self.arte_cache:
                    self.arte_cache.pop(next(iter(self.arte_cache)))
                self.arte_cache[pista.imagen]=datos
        if clave!=self.previa_clave:
            return
        if pista is None:
            if not self.actual:
                self.ui_text(self.titulo,'Vista previa no disponible')
                self.ui_text(self.artista,'Pulsa Analizar para reintentar')
            return
        for l,v in ((self.titulo,pista.titulo),(self.artista,pista.artista)):
            l.setProperty('ui_source',None)
            l.setProperty('ui_tip',None)
            l.setToolTip(safe_tip(v))
            l.setText(l.fontMetrics().elidedText(v,Qt.TextElideMode.ElideRight,268))
        self.actual=pista.imagen
        if datos:
            self.arte(pista.imagen,datos)
        elif pista.imagen in self.arte_cache:
            self.arte(pista.imagen,self.arte_cache[pista.imagen])

    def analizar(self):
        if self.cargando or self.pendientes:
            return
        valores=self.url.text().split()
        if not valores:
            self.ui_text(self.info,'Pega un enlace de Spotify en el campo superior.')
            return
        self.cargar(valores,False)
    def archivos(self):
        rutas,_=QFileDialog.getOpenFileNames(self,self.t('Importar audio o vídeo'),'',self.t('Multimedia')+' (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)',options=QFileDialog.Option.DontUseNativeDialog)
        if rutas:
            self.cargar(rutas,True)
    def cargar(self,valores,local):
        self.cargando=True
        self.bloquear(True)
        self.ui_text(self.info,'Leyendo archivos…' if local else 'Consultando fichas públicas de Spotify…')
        def tarea():
            filas,avisos=[],[]
            for valor in valores:
                try:
                    if local:
                        filas.append(('Archivos locales',replace(cat.local(valor),numero=len(filas)+1)))
                    else:
                        titulo,tracks,nota=cat.importar(valor)
                        tipo,_=cat.enlace(valor)
                        filas.extend((titulo if tipo!='track' else '',t) for t in tracks)
                        if nota:
                            avisos.append(nota)
                except Exception as exc:
                    avisos.append(str(exc))
            self.s.lote.emit((filas,avisos))
        self.pool.submit(tarea)
    def agregar(self,data):
        filas,avisos=data
        claves={t.codigo for _,t in self.datos}
        inicio=len(self.datos)
        self.tabla.blockSignals(True)
        for grupo,t in filas:
            if t.codigo in claves:
                continue
            claves.add(t.codigo)
            i=len(self.datos)
            self.datos.append((grupo,t))
            self.tabla.insertRow(i)
            for j,txt in enumerate((t.titulo,t.artista or '—','Pendiente')):
                item=QTableWidgetItem(self.t(txt) if j==2 else txt)
                item.setToolTip(safe_tip(self.t(txt) if j==2 else txt))
                if j==2: item.setData(Qt.ItemDataRole.UserRole,txt)
                if j==0:
                    item.setCheckState(Qt.CheckState.Checked)
                self.tabla.setItem(i,j,item)
        self.tabla.blockSignals(False)
        self.cargando=False
        self.bloquear(False)
        self.vacio.setVisible(not self.datos)
        if len(self.datos)>inicio:
            self.tabla.setCurrentCell(inicio,0)
            self.url.clear()
        self.ui_text(self.info,f'Pistas nuevas: {len(self.datos)-inicio}. '+'\n'.join(avisos)[:210])
        self.ui_tip(self.info,'\n'.join(avisos))
        self.contar()
    def marcar(self,valor):
        self.tabla.blockSignals(True)
        for i in range(len(self.datos)):
            self.tabla.item(i,0).setCheckState(Qt.CheckState.Checked if valor else Qt.CheckState.Unchecked)
        self.tabla.blockSignals(False)
        self.contar()
    def elegidas(self):
        return [i for i in range(len(self.datos)) if self.tabla.item(i,0).checkState()==Qt.CheckState.Checked]
    def contar(self,*args):
        n=len(self.elegidas())
        self.ui_text(self.cuenta,f'COLA   /   {n} DE {len(self.datos)}')
        self.start.setEnabled(bool(self.pendientes) or (n>0 and not self.cargando))
        if not self.pendientes:
            self.ui_text(self.start,f'Guardar ({n})' if n else 'Guardar')
    def limpiar(self):
        self.datos.clear()
        self.rutas.clear()
        self.tabla.setRowCount(0)
        self.vacio.show()
        self.progreso.setValue(0)
        self.ver(-1)
        self.contar()
        self.ui_text(self.info,'Cola vacía. Los archivos guardados se conservan.')
    def ver(self,i,*args):
        self.previa_timer.stop()
        self.previa_clave=None
        t=self.datos[i][1] if 0<=i<len(self.datos) else None
        for l,v in [(self.titulo,t.titulo if t else 'Sin selección'),(self.artista,t.artista if t else 'Elige una canción de la cola')]:
            l.setProperty('ui_source',None if t else v)
            l.setProperty('ui_tip',None if t else v)
            rendered=v if t else self.t(v)
            l.setToolTip(safe_tip(rendered))
            l.setText(l.fontMetrics().elidedText(rendered,Qt.TextElideMode.ElideRight,268))
        self.actual=(t.imagen or ('track:'+t.codigo if not t.archivo else '')) if t else ''
        self.cover.setPixmap(self.placeholder.scaled(272,210,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation))
        url=self.actual
        if url in self.arte_cache:
            self.arte(url,self.arte_cache[url])
        elif url:
            def obtener():
                try:
                    if url.startswith('track:'):
                        _,imagen=miniatura_publica('track',url[6:])
                        if imagen:
                            self.s.arte.emit(url,cat.leer(imagen,4_000_000))
                    else:
                        self.s.arte.emit(url,cat.leer(url,4_000_000))
                except Exception:
                    return
            self.pool.submit(obtener)
    def animar_portada(self):
        self._cover_anim.stop()
        self._cover_anim.setStartValue(0.65)
        self._cover_anim.setEndValue(1.0)
        self._cover_anim.start()
    def arte(self,url,datos):
        if len(self.arte_cache)>=50 and url not in self.arte_cache:
            self.arte_cache.pop(next(iter(self.arte_cache)))
        self.arte_cache[url]=datos
        if url==self.actual:
            pix=QPixmap()
            if pix.loadFromData(datos):
                self.cover.setPixmap(pix.scaled(272,210,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation))
                self.animar_portada()
    def abrir(self,i,j):
        if i in self.rutas:
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.rutas[i])))
        elif not self.datos[i][1].archivo:
            QDesktopServices.openUrl(QUrl('https://open.spotify.com/track/'+self.datos[i][1].codigo))
    def bloquear(self,b):
        for w in (self.url,self.go,self.files,self.clear,self.folder,self.fmt,self.ajustes,self.todos,self.ninguna,self.tabla):
            w.setEnabled(not b)
        self.kbps.setEnabled(not b and self.fmt.currentText() not in ('FLAC','WAV'))
        self.contar()
    def iniciar(self):
        if self.pendientes:
            self.parar.set()
            self.ui_text(self.info,'Deteniendo. Se esperará a que finalicen las solicitudes activas.')
            return
        ids=self.elegidas()
        if not ids or self.cargando:
            return
        self.parar.clear()
        fmt=self.fmt.currentText()
        self.cfg.setValue('fmt',fmt)
        self.cfg.setValue('kbps',self.kbps.currentText())
        opt=m.Opciones(self.ruta,fmt,self.kbps.currentText().split()[0],m.NOMBRES.index(self.cfg.value('estilo',m.NOMBRES[0])),
                       self.cfg.value('num',True,type=bool),self.cfg.value('letras',False,type=bool),self.cfg.value('freq','Original'))
        self.pendientes=len(ids)
        self.bien=0
        self.incompletas=0
        self.progreso.setRange(0,len(ids))
        self.progreso.setValue(0)
        self.bloquear(True)
        self.ui_text(self.start,'Detener')
        self.ui_text(self.info,'Procesando la selección. Puedes detener la cola y retomarla después.')
        def tarea(i,grupo,t):
            try:
                dest=opt.destino/m.limpiar(grupo) if grupo else opt.destino
                salida=m.procesar(t,replace(opt,destino=dest),self.parar,lambda txt:self.s.estado.emit(i,txt))
            except m.Detenido:
                salida=(None,'Detenida')
            except Exception as exc:
                salida=(None,'Error · '+str(exc))
            self.s.fin.emit(i,salida)
        for i in ids:
            self.estado(i,'En cola')
            self.pool.submit(tarea,i,*self.datos[i])
    def estado(self,i,txt):
        item=self.tabla.item(i,2)
        self.tabla.blockSignals(True)
        item.setData(Qt.ItemDataRole.UserRole,txt)
        item.setText(self.t(txt))
        item.setToolTip(safe_tip(self.t(txt)))
        item.setForeground(QColor('#ff9da4' if txt.startswith('Error') else '#c5a7ff'))
        self.tabla.blockSignals(False)
    def fin(self,i,result):
        ruta,txt=result
        self.estado(i,txt)
        self.pendientes-=1
        if ruta:
            self.bien+=1
            if ' · sin ' in txt:
                self.incompletas+=1
            self.rutas[i]=ruta
            self.tabla.item(i,0).setCheckState(Qt.CheckState.Unchecked)
        self.progreso.setValue(self.progreso.maximum()-self.pendientes)
        if not self.pendientes:
            self.bloquear(False)
            nota=f' {self.incompletas} con datos pendientes.' if self.incompletas else ''
            self.ui_text(self.info,f'{self.bien} de {self.progreso.maximum()} guardadas.{nota} Pasa el cursor por el estado para ver detalles.')
    def closeEvent(self,event):
        if self.pendientes or self.cargando:
            self.parar.set()
            self.ui_text(self.info,'Esperando el cierre de los trabajos. Vuelve a cerrar al finalizar.')
            event.ignore()
        else:
            self.previa_timer.stop()
            self.previa_clave=None
            self.previa_pool.shutdown(wait=False,cancel_futures=True)
            self.pool.shutdown(wait=False,cancel_futures=True)
            if hasattr(self,'update_timer'): self.update_timer.stop()
            self.update_pool.shutdown(wait=False,cancel_futures=True)
            QApplication.instance().removeTranslator(self.qt_translator)
            event.accept()

if __name__=='__main__':
    if sys.platform=='win32':
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID('FaelWTF.SpoMusic.Visual.021')
        except Exception:
            pass
    app=QApplication(sys.argv)
    app.setApplicationName('SpoMusic')
    app.setWindowIcon(QIcon(str(Path(__file__).resolve().parent/'art'/'SpoMusic.ico')))
    ventana=Ventana()
    ventana.show()
    sys.exit(app.exec())
