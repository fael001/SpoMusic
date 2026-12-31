"""FAEL Audio para Windows. Interfaz y cola de trabajos."""
import os, sys, threading, json
from dataclasses import replace
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlencode
from PyQt6.QtCore import Qt, QObject, pyqtSignal, QUrl, QSize, QSettings, QTimer, QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QIcon,QDesktopServices,QColor,QPainter,QPen,QLinearGradient,QFont,QPixmap,QImage
from PyQt6.QtWidgets import (QApplication,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QLineEdit,
    QTableWidget,QTableWidgetItem,QHeaderView,QAbstractItemView,QFileDialog,QComboBox,QCheckBox,QProgressBar,
    QDialog,QFormLayout,QMessageBox,QFrame,QGraphicsOpacityEffect)
import catalogo as cat
import motor as m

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
QToolTip {background:#211a2e;color:#f4f0ff;border:1px solid #8059c4;padding:7px}
'''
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

class Ventana(QWidget):
    def __init__(self,config=None):
        super().__init__()
        self.setObjectName('root')
        self.setWindowTitle('SpoMusic · Edición Visual 0.2.1.5')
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
        self.logo=label('')
        mark=marca_integrada(self.art/'word.png')
        self.logo.setPixmap(mark.scaled(216,78,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation))
        self.logo.setToolTip('SpoMusic · Identidad visual')
        brand=box(top,True,2)
        brand.addWidget(self.logo)
        brand.addWidget(label('FAELWTF  /  EDICIÓN VISUAL 0.2.1.5','cap'))
        top.addStretch()
        self.files=button('＋  Archivos locales',self.archivos)
        self.ajustes=button('⚙  Ajustes',self.configurar)
        top.addWidget(self.files)
        top.addWidget(self.ajustes)
        main=box(root,False,16)
        left=card(main,1)
        left.addWidget(label('01  /  BIBLIOTECA','cap'))
        left.addWidget(label('Importar desde Spotify','title'))
        link=box(left)
        self.url=QLineEdit()
        self.url.setClearButtonEnabled(True)
        self.url.setPlaceholderText('Pega un enlace de canción, álbum o playlist')
        self.url.returnPressed.connect(self.analizar)
        self.url.textChanged.connect(self.preparar_previa)
        link.addWidget(self.url,1)
        self.go=button('Analizar',self.analizar,True)
        link.addWidget(self.go)
        line=box(left)
        self.cuenta=label('Cola vacía','cap')
        line.addWidget(self.cuenta)
        line.addStretch()
        self.todos=button('Todas',lambda:self.marcar(True))
        self.ninguna=button('Ninguna',lambda:self.marcar(False))
        self.clear=button('Limpiar',self.limpiar)
        for b in (self.todos,self.ninguna,self.clear):
            b.setStyleSheet('font-size:12px;padding:5px 9px')
            line.addWidget(b)
        self.tabla=QTableWidget(0,3)
        self.tabla.setHorizontalHeaderLabels(['  Canción','Artista','Estado'])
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
        self.vacio=label('Selecciona un enlace o un archivo de tu equipo.\nAquí aparecerán las canciones que puedes guardar.','empty')
        self.vacio.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.vacio.setParent(self.tabla.viewport())
        self.vacio.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.tabla.viewport().installEventFilter(self)
        out=box(left)
        self.folder=button('Destino',self.carpeta)
        out.addWidget(self.folder)
        self.dest=label('','sub')
        self.dest.setMinimumWidth(1)
        out.addWidget(self.dest,1)
        out.addWidget(button('Abrir carpeta',self.abrir_carpeta))
        right=card(main)
        right.parentWidget().setFixedWidth(318)
        right.addWidget(label('02  /  VISTA PREVIA','cap'))
        self.cover=label('')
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
        self.titulo=label('Sin selección','title')
        self.artista=label('Elige una canción de la cola','sub')
        for l in (self.titulo,self.artista):
            l.setFixedWidth(272)
            right.addWidget(l)
        right.addStretch()
        right.addWidget(label('FORMATO DE SALIDA','cap'))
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
        self.start=button('Guardar selección',self.iniciar,True)
        right.addWidget(self.start)
        self.info=label('Listo. Usa archivos y fuentes con permiso de descarga.','sub')
        self.info.setObjectName('status')
        self.info.setWordWrap(True)
        self.info.setFixedHeight(42)
        root.addWidget(self.info)
        self.actualizar_destino()
        self.contar()
    def eventFilter(self,obj,e):
        if hasattr(self,'vacio') and obj==self.tabla.viewport() and e.type()==e.Type.Resize:
            self.vacio.setGeometry(obj.rect())
        return super().eventFilter(obj,e)
    def formato(self):
        self.kbps.setEnabled(not self.pendientes and self.fmt.currentText() not in ('FLAC','WAV'))
    def actualizar_destino(self):
        self.dest.setToolTip(str(self.ruta))
        self.dest.setText(self.dest.fontMetrics().elidedText(str(self.ruta),Qt.TextElideMode.ElideMiddle,295))
    def carpeta(self):
        d=QFileDialog.getExistingDirectory(self,'Carpeta de destino',str(self.ruta))
        if d:
            self.ruta=Path(d)
            self.cfg.setValue('dir',d)
            self.actualizar_destino()
    def abrir_carpeta(self):
        try:
            self.ruta.mkdir(exist_ok=True,parents=True)
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.ruta)))
        except OSError as exc:
            self.info.setText(str(exc))
    def configurar(self):
        dlg=QDialog(self)
        dlg.setWindowTitle('Ajustes de SpoMusic')
        dlg.setMinimumWidth(460)
        form=QFormLayout(dlg)
        form.setSpacing(16)
        estilo=combo(m.NOMBRES,self.cfg.value('estilo',m.NOMBRES[0]))
        freq=combo(['Original','44100','48000'],self.cfg.value('freq','Original'))
        num=QCheckBox('Numerar las pistas')
        num.setChecked(self.cfg.value('num',True,type=bool))
        letras=QCheckBox('Buscar letras en LRCLIB')
        letras.setChecked(self.cfg.value('letras',False,type=bool))
        form.addRow('Nombre',estilo)
        form.addRow('Frecuencia en Hz',freq)
        form.addRow(num)
        form.addRow(letras)
        help=label('Las letras son opcionales. Si activas esta opción se envían el título, artista, álbum y duración a LRCLIB. Opus usa 48 kHz.','sub')
        help.setWordWrap(True)
        form.addRow(help)
        buttons=QHBoxLayout()
        buttons.addWidget(button('Cancelar',dlg.reject))
        buttons.addWidget(button('Guardar',dlg.accept,True))
        form.addRow(buttons)
        if dlg.exec():
            for k,v in [('estilo',estilo.currentText()),('freq',freq.currentText()),('num',num.isChecked()),('letras',letras.isChecked())]:
                self.cfg.setValue(k,v)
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
        self.titulo.setText('Cargando portada…')
        self.artista.setText('Consultando ficha pública')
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
                self.titulo.setText('Vista previa no disponible')
                self.artista.setText('Pulsa Analizar para reintentar')
            return
        for l,v in ((self.titulo,pista.titulo),(self.artista,pista.artista)):
            l.setToolTip(v)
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
            self.info.setText('Pega un enlace de Spotify en el campo superior.')
            return
        self.cargar(valores,False)
    def archivos(self):
        rutas,_=QFileDialog.getOpenFileNames(self,'Importar audio o vídeo','','Multimedia (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)')
        if rutas:
            self.cargar(rutas,True)
    def cargar(self,valores,local):
        self.cargando=True
        self.bloquear(True)
        self.info.setText('Leyendo archivos…' if local else 'Consultando fichas públicas de Spotify…')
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
                item=QTableWidgetItem(txt)
                item.setToolTip(txt)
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
        self.info.setText(f'{len(self.datos)-inicio} pistas nuevas. '+' '.join(avisos)[:210])
        self.info.setToolTip('\n'.join(avisos))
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
        self.cuenta.setText(f'COLA   /   {n} DE {len(self.datos)}')
        self.start.setEnabled(bool(self.pendientes) or (n>0 and not self.cargando))
        if not self.pendientes:
            self.start.setText(f'Guardar selección ({n})' if n else 'Guardar selección')
    def limpiar(self):
        self.datos.clear()
        self.rutas.clear()
        self.tabla.setRowCount(0)
        self.vacio.show()
        self.progreso.setValue(0)
        self.ver(-1)
        self.contar()
        self.info.setText('Cola vacía. Los archivos guardados se conservan.')
    def ver(self,i,*args):
        self.previa_timer.stop()
        self.previa_clave=None
        t=self.datos[i][1] if 0<=i<len(self.datos) else None
        for l,v in [(self.titulo,t.titulo if t else 'Sin selección'),(self.artista,t.artista if t else 'Elige una canción de la cola')]:
            l.setToolTip(v)
            l.setText(l.fontMetrics().elidedText(v,Qt.TextElideMode.ElideRight,268))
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
            self.info.setText('Deteniendo. Se esperará a que finalicen las solicitudes activas.')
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
        self.start.setText('Detener')
        self.info.setText('Procesando la selección. Puedes detener la cola y retomarla después.')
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
        item.setText(txt)
        item.setToolTip(txt)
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
            self.info.setText(f'{self.bien} de {self.progreso.maximum()} guardadas.{nota} Pasa el cursor por el estado para ver detalles.')
    def closeEvent(self,event):
        if self.pendientes or self.cargando:
            self.parar.set()
            self.info.setText('Esperando el cierre de los trabajos. Vuelve a cerrar al finalizar.')
            event.ignore()
        else:
            self.previa_timer.stop()
            self.previa_clave=None
            self.previa_pool.shutdown(wait=False,cancel_futures=True)
            self.pool.shutdown(wait=False,cancel_futures=True)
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
