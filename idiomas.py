"""Presentation-only locale catalog (GPL-3.0-only).

Pass application-owned display strings, not metadata, paths or persisted IDs.
Unknown strings and unknown locales retain the original Spanish unchanged.
"""
import re

LANGS = (('es', 'Español'), ('en', 'English'), ('pt-BR', 'Português (Brasil)'), ('fr', 'Français'), ('ru', 'Русский'), ('zh-CN', '简体中文'), ('ja', '日本語'), ('zh-TW', '繁體中文'))

# Spanish is the canonical source language and the legacy engine's status vocabulary.
# The tuple contains English and Brazilian Portuguese, respectively.
_MESSAGES = {
    'Multimedia': ('Media files', 'Arquivos de mídia'),
    'Buscando actualizaciones.': ('Checking for updates.', 'Buscando atualizações.'),
    'SpoMusic · Identidad visual': ('SpoMusic · Visual identity', 'SpoMusic · Identidade visual'),
    '＋  Archivos locales': ('＋  Local files', '＋  Arquivos locais'),
    '+  Archivos locales': ('+  Local files', '+  Arquivos locais'),
    '⚙  Ajustes': ('⚙  Settings', '⚙  Configurações'),
    'Archivos locales': ('Local files', 'Arquivos locais'),
    'Ajustes': ('Settings', 'Configurações'),
    '01  /  BIBLIOTECA': ('01  /  LIBRARY', '01  /  BIBLIOTECA'),
    'Importar desde Spotify': ('Import from Spotify', 'Importar do Spotify'),
    'Pega un enlace de canción, álbum o playlist': ('Paste a song, album or playlist link', 'Cole um link de faixa, álbum ou playlist'),
    'Analizar': ('Analyze', 'Analisar'),
    'Cola vacía': ('Empty queue', 'Fila vazia'),
    'Todas': ('All', 'Todas'),
    'Ninguna': ('None', 'Nenhuma'),
    'Limpiar': ('Clear', 'Limpar'),
    '  Canción': ('  Track', '  Faixa'),
    'Canción': ('Track', 'Faixa'),
    'Artista': ('Artist', 'Artista'),
    'Estado': ('Status', 'Status'),
    'Selecciona un enlace o un archivo de tu equipo.\nAquí aparecerán las canciones que puedes guardar.':
        ('Select a link or a file on your computer.\nTracks you can save will appear here.',
         'Selecione um link ou um arquivo do computador.\nAs faixas que você pode salvar serão exibidas aqui.'),
    'Destino': ('Destination', 'Destino'),
    'Abrir carpeta': ('Open folder', 'Abrir pasta'),
    '02  /  VISTA PREVIA': ('02  /  PREVIEW', '02  /  PRÉVIA'),
    'Sin selección': ('No selection', 'Nenhuma seleção'),
    'Elige una canción de la cola': ('Choose a track from the queue', 'Escolha uma faixa da fila'),
    'FORMATO DE SALIDA': ('OUTPUT FORMAT', 'FORMATO DE SAÍDA'),
    'Guardar selección': ('Save selection', 'Salvar seleção'),
    'Listo. Usa archivos y fuentes con permiso de descarga.':
        ('Ready. Use files and sources you have permission to download.',
         'Pronto. Use arquivos e fontes com permissão de download.'),
    'Carpeta de destino': ('Destination folder', 'Pasta de destino'),
    'Ajustes de SpoMusic': ('SpoMusic settings', 'Configurações do SpoMusic'),
    'Artista - Título': ('Artist - Title', 'Artista - Título'),
    'Título - Artista': ('Title - Artist', 'Título - Artista'),
    'Título': ('Title', 'Título'),
    'Nombre': ('File name', 'Nome do arquivo'),
    'Frecuencia en Hz': ('Sample rate in Hz', 'Taxa de amostragem em Hz'),
    'Original': ('Original', 'Original'),
    'Numerar las pistas': ('Number tracks', 'Numerar faixas'),
    'Buscar letras en LRCLIB': ('Find lyrics on LRCLIB', 'Buscar letras no LRCLIB'),
    'Las letras son opcionales. Si activas esta opción se envían el título, artista, álbum y duración a LRCLIB. Opus usa 48 kHz.':
        ('Lyrics are optional. If enabled, the title, artist, album and duration are sent to LRCLIB. Opus uses 48 kHz.',
         'As letras são opcionais. Ao ativar esta opção, título, artista, álbum e duração são enviados ao LRCLIB. O Opus usa 48 kHz.'),
    'Cancelar': ('Cancel', 'Cancelar'),
    'Guardar': ('Save', 'Salvar'),
    'Cargando portada…': ('Loading cover art…', 'Carregando capa…'),
    'Cargando portada.': ('Loading cover art.', 'Carregando capa.'),
    'Consultando ficha pública': ('Looking up public metadata', 'Consultando dados públicos'),
    'Vista previa no disponible': ('Preview unavailable', 'Prévia indisponível'),
    'Pulsa Analizar para reintentar': ('Click Analyze to retry', 'Clique em Analisar para tentar novamente'),
    'Pega un enlace de Spotify en el campo superior.':
        ('Paste a Spotify link in the field above.', 'Cole um link do Spotify no campo acima.'),
    'Importar audio o vídeo': ('Import audio or video', 'Importar áudio ou vídeo'),
    'Multimedia (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)':
        ('Media files (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)',
         'Arquivos de mídia (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)'),
    'Leyendo archivos…': ('Reading files…', 'Lendo arquivos…'),
    'Leyendo archivos.': ('Reading files.', 'Lendo arquivos.'),
    'Consultando fichas públicas de Spotify…': ('Looking up public Spotify metadata…', 'Consultando dados públicos do Spotify…'),
    'Consultando fichas públicas de Spotify.': ('Looking up public Spotify metadata.', 'Consultando dados públicos do Spotify.'),
    'Pendiente': ('Pending', 'Pendente'),
    'Cola vacía. Los archivos guardados se conservan.':
        ('Queue cleared. Saved files are kept.', 'Fila vazia. Os arquivos salvos são mantidos.'),
    'Deteniendo. Se esperará a que finalicen las solicitudes activas.':
        ('Stopping. Waiting for active requests to finish.', 'Parando. Aguardando o término das solicitações ativas.'),
    'Detener': ('Stop', 'Parar'),
    'Procesando la selección. Puedes detener la cola y retomarla después.':
        ('Processing selection. You can stop the queue and resume it later.',
         'Processando a seleção. Você pode parar a fila e retomá-la depois.'),
    'Detenida': ('Stopped', 'Interrompida'),
    'Detenido': ('Stopped', 'Interrompido'),
    'En cola': ('Queued', 'Na fila'),
    'Esperando el cierre de los trabajos. Vuelve a cerrar al finalizar.':
        ('Waiting for jobs to finish. Close again once they have finished.',
         'Aguardando a conclusão das tarefas. Feche novamente quando terminarem.'),
    'Buscando coincidencias…': ('Searching for matches…', 'Buscando correspondências…'),
    'Obteniendo audio…': ('Getting audio…', 'Obtendo áudio…'),
    'Recuperando datos…': ('Recovering metadata…', 'Recuperando metadados…'),
    'Escribiendo etiquetas…': ('Writing tags…', 'Gravando etiquetas…'),
    'Buscando portada y álbum…': ('Searching for cover art and album…', 'Buscando capa e álbum…'),
    'Buscando coincidencias.': ('Searching for matches.', 'Buscando correspondências.'),
    'Obteniendo audio.': ('Getting audio.', 'Obtendo áudio.'),
    'Recuperando datos.': ('Recovering metadata.', 'Recuperando metadados.'),
    'Escribiendo etiquetas.': ('Writing tags.', 'Gravando etiquetas.'),
    'Buscando portada y álbum.': ('Searching for cover art and album.', 'Buscando capa e álbum.'),
    'Guardada': ('Saved', 'Salva'),
    'Ya guardada': ('Already saved', 'Já salva'),
    'Actualizada': ('Updated', 'Atualizada'),
    'Sin coincidencia fiable de artista, título y duración.':
        ('No reliable match for artist, title and duration.', 'Nenhuma correspondência confiável de artista, título e duração.'),
    'El proveedor limitó el acceso. Intenta más tarde.':
        ('The provider limited access. Try again later.', 'O provedor limitou o acesso. Tente mais tarde.'),
    'No se pudo obtener el audio.': ('Could not obtain the audio.', 'Não foi possível obter o áudio.'),
    'Se descartó la coincidencia al verificar la grabación.':
        ('The match was rejected when checking the recording.', 'A correspondência foi descartada ao verificar a gravação.'),
    'Falta FFmpeg. Ejecuta INSTALAR.cmd en la carpeta extraída.':
        ('FFmpeg is missing. Run INSTALAR.cmd in the extracted folder.',
         'O FFmpeg está ausente. Execute INSTALAR.cmd na pasta extraída.'),
    'Falta FFmpeg. Abre INSTALAR.cmd para instalar las dependencias.':
        ('FFmpeg is missing. Open INSTALAR.cmd to install the dependencies.',
         'O FFmpeg está ausente. Abra INSTALAR.cmd para instalar as dependências.'),
    'Conversión fallida.': ('Conversion failed.', 'Falha na conversão.'),
    'El archivo cambió durante la revisión. Se conservó tu versión.':
        ('The file changed during verification. Your version was kept.',
         'O arquivo mudou durante a verificação. Sua versão foi mantida.'),
    'Registro modificado. Se conserva el original.':
        ('Record changed. The original was kept.', 'Registro modificado. O original foi mantido.'),
    'Duración inesperada del archivo descargado. Se descarta la copia.':
        ('Unexpected duration of the downloaded file. The copy was discarded.',
         'Duração inesperada do arquivo baixado. A cópia foi descartada.'),
    'Demasiados archivos con el mismo nombre.': ('Too many files with the same name.', 'Muitos arquivos com o mesmo nome.'),
    'Usa un enlace de open.spotify.com o una URI spotify:':
        ('Use an open.spotify.com link or a spotify: URI.', 'Use um link de open.spotify.com ou uma URI spotify:'),
    'Se espera una canción, un álbum o una playlist.':
        ('A track, album or playlist is required.', 'É necessário informar uma faixa, um álbum ou uma playlist.'),
    'La respuesta supera el límite de tamaño.': ('The response exceeds the size limit.', 'A resposta excede o limite de tamanho.'),
    'Spotify no devolvió una ficha pública. Comprueba el enlace o la privacidad.':
        ('Spotify did not return public metadata. Check the link or privacy settings.',
         'O Spotify não retornou dados públicos. Verifique o link ou as configurações de privacidade.'),
    'La estructura de Spotify cambió o el contenido no está disponible.':
        ('Spotify changed its structure or the content is unavailable.',
         'A estrutura do Spotify mudou ou o conteúdo está indisponível.'),
    'No se pudo identificar el contenido.': ('Could not identify the content.', 'Não foi possível identificar o conteúdo.'),
    'No hay canciones públicas identificables en este enlace.':
        ('There are no identifiable public tracks in this link.', 'Não há faixas públicas identificáveis neste link.'),
    'La ficha puede estar incompleta. Solo se incluyen las pistas visibles.':
        ('The metadata may be incomplete. Only visible tracks are included.',
         'Os dados podem estar incompletos. Apenas as faixas visíveis são incluídas.'),
    'El archivo no existe.': ('The file does not exist.', 'O arquivo não existe.'),
    'No hay audio reconocible para etiquetar.':
        ('No recognizable audio to tag.', 'Nenhum áudio reconhecível para etiquetar.'),
    'Idioma': ('Language', 'Idioma'),
    'Idioma de la aplicación': ('Application language', 'Idioma do aplicativo'),
    'Buscar actualizaciones': ('Check for updates', 'Buscar atualizações'),
    'Comprobar al iniciar': ('Check at startup', 'Verificar ao iniciar'),
    'Comprobar actualizaciones al iniciar': ('Check for updates at startup', 'Buscar atualizações ao iniciar'),
    'Buscando actualizaciones…': ('Checking for updates…', 'Buscando atualizações…'),
    'Buscando actualizaciones...': ('Checking for updates...', 'Buscando atualizações...'),
    'No hay actualizaciones disponibles.': ('No updates available.', 'Não há atualizações disponíveis.'),
    'No se pudo comprobar la actualización.': ('Could not check for updates.', 'Não foi possível verificar se há atualizações.'),
    'Nueva versión disponible': ('New version available', 'Nova versão disponível'),
    'Cambios de la versión': ('Release notes', 'Notas da versão'),
    'Ver cambios': ('View changes', 'Ver alterações'),
    'Abrir publicación oficial': ('Open official release', 'Abrir versão oficial'),
    'Cerrar': ('Close', 'Fechar'),
    'No hay notas de la versión.': ('No release notes available.', 'Não há notas da versão.'),
    'Versión actual: {current}\nNueva versión: {version}':
        ('Current version: {current}\nNew version: {version}', 'Versão atual: {current}\nNova versão: {version}'),
    'Actualizaciones': ('Updates', 'Atualizações'),
    'Actualización disponible': ('Update available', 'Atualização disponível'),
    'Ya tienes la versión más reciente.': ('You have the latest version.', 'Você tem a versão mais recente.'),
    'No se descargan ni instalan actualizaciones automáticamente.':
        ('Updates are not downloaded or installed automatically.', 'As atualizações não são baixadas nem instaladas automaticamente.'),
}

# Static translations for Français, Русский, 简体中文, 日本語, 繁體中文.
_EXTRA = {
    'Multimedia': ('Fichiers multimédias', 'Медиафайлы', '媒体文件', 'メディアファイル', '媒體檔案'),
    'Buscando actualizaciones.': ('Recherche de mises à jour.', 'Проверка обновлений.', '正在检查更新。', '更新を確認中。', '正在檢查更新。'),
    'SpoMusic · Identidad visual': ('SpoMusic · Identité visuelle', 'SpoMusic · Фирменный стиль', 'SpoMusic · 视觉标识', 'SpoMusic · ビジュアルアイデンティティ', 'SpoMusic · 視覺識別'),
    '＋  Archivos locales': ('＋  Fichiers locaux', '＋  Локальные файлы', '＋  本地文件', '＋  ローカルファイル', '＋  本機檔案'),
    '+  Archivos locales': ('+  Fichiers locaux', '+  Локальные файлы', '+  本地文件', '+  ローカルファイル', '+  本機檔案'),
    '⚙  Ajustes': ('⚙  Paramètres', '⚙  Настройки', '⚙  设置', '⚙  設定', '⚙  設定'),
    'Archivos locales': ('Fichiers locaux', 'Локальные файлы', '本地文件', 'ローカルファイル', '本機檔案'),
    'Ajustes': ('Paramètres', 'Настройки', '设置', '設定', '設定'),
    '01  /  BIBLIOTECA': ('01  /  BIBLIOTHÈQUE', '01  /  БИБЛИОТЕКА', '01  /  音乐库', '01  /  ライブラリ', '01  /  音樂庫'),
    'Importar desde Spotify': ('Importer depuis Spotify', 'Импорт из Spotify', '从 Spotify 导入', 'Spotify からインポート', '從 Spotify 匯入'),
    'Pega un enlace de canción, álbum o playlist': ("Collez un lien de titre, d'album ou de playlist", 'Вставьте ссылку на трек, альбом или плейлист', '粘贴歌曲、专辑或播放列表链接', '曲、アルバム、プレイリストのリンクを貼り付け', '貼上歌曲、專輯或播放清單連結'),
    'Analizar': ('Analyser', 'Анализировать', '分析', '分析', '分析'),
    'Cola vacía': ('File vide', 'Очередь пуста', '队列为空', 'キューが空です', '佇列為空'),
    'Todas': ('Tout', 'Все', '全选', 'すべて', '全選'),
    'Ninguna': ('Aucun', 'Ни одного', '全不选', '選択なし', '全不選'),
    'Limpiar': ('Effacer', 'Очистить', '清空', 'クリア', '清空'),
    '  Canción': ('  Titre', '  Трек', '  歌曲', '  曲', '  歌曲'),
    'Canción': ('Titre', 'Трек', '歌曲', '曲', '歌曲'),
    'Artista': ('Artiste', 'Исполнитель', '艺术家', 'アーティスト', '藝人'),
    'Estado': ('État', 'Статус', '状态', '状態', '狀態'),
    'Selecciona un enlace o un archivo de tu equipo.\nAquí aparecerán las canciones que puedes guardar.': ('Sélectionnez un lien ou un fichier sur votre ordinateur.\nLes titres à enregistrer apparaîtront ici.', 'Выберите ссылку или файл на компьютере.\nЗдесь появятся треки, доступные для сохранения.', '选择链接或电脑上的文件。\n可保存的歌曲将显示在此处。', 'リンクまたはコンピューター上のファイルを選択してください。\n保存可能な曲がここに表示されます。', '選擇連結或電腦上的檔案。\n可儲存的歌曲將顯示於此。'),
    'Destino': ('Destination', 'Папка назначения', '保存位置', '保存先', '儲存位置'),
    'Abrir carpeta': ('Ouvrir le dossier', 'Открыть папку', '打开文件夹', 'フォルダーを開く', '開啟資料夾'),
    '02  /  VISTA PREVIA': ('02  /  APERÇU', '02  /  ПРЕДПРОСМОТР', '02  /  预览', '02  /  プレビュー', '02  /  預覽'),
    'Sin selección': ('Aucune sélection', 'Ничего не выбрано', '未选择', '未選択', '未選取'),
    'Elige una canción de la cola': ('Choisissez un titre dans la file', 'Выберите трек в очереди', '从队列选择歌曲', 'キューから曲を選択', '從佇列選取歌曲'),
    'FORMATO DE SALIDA': ('FORMAT DE SORTIE', 'ФОРМАТ ВЫВОДА', '输出格式', '出力形式', '輸出格式'),
    'Guardar selección': ('Enregistrer la sélection', 'Сохранить выбранное', '保存所选', '選択項目を保存', '儲存所選'),
    'Listo. Usa archivos y fuentes con permiso de descarga.': ('Prêt. Utilisez des fichiers et sources dont le téléchargement est autorisé.', 'Готово. Используйте файлы и источники, разрешённые для скачивания.', '就绪。请使用获准下载的文件和来源。', '準備完了。ダウンロードの許可を得たファイルやソースを使用してください。', '就緒。請使用獲准下載的檔案和來源。'),
    'Carpeta de destino': ('Dossier de destination', 'Папка назначения', '目标文件夹', '保存先フォルダー', '目的地資料夾'),
    'Ajustes de SpoMusic': ('Paramètres de SpoMusic', 'Настройки SpoMusic', 'SpoMusic 设置', 'SpoMusic の設定', 'SpoMusic 設定'),
    'Artista - Título': ('Artiste - Titre', 'Исполнитель - Название', '艺术家 - 标题', 'アーティスト - タイトル', '藝人 - 標題'),
    'Título - Artista': ('Titre - Artiste', 'Название - Исполнитель', '标题 - 艺术家', 'タイトル - アーティスト', '標題 - 藝人'),
    'Título': ('Titre', 'Название', '标题', 'タイトル', '標題'),
    'Nombre': ('Nom du fichier', 'Имя файла', '文件名', 'ファイル名', '檔案名稱'),
    'Frecuencia en Hz': ("Fréquence d'échantillonnage en Hz", 'Частота дискретизации, Гц', '采样率（Hz）', 'サンプリング周波数 (Hz)', '取樣率（Hz）'),
    'Original': ('Original', 'Исходная', '原始', '元の値', '原始'),
    'Numerar las pistas': ('Numéroter les titres', 'Нумеровать треки', '为歌曲编号', '曲に番号を付ける', '為歌曲編號'),
    'Buscar letras en LRCLIB': ('Rechercher des paroles sur LRCLIB', 'Искать тексты песен в LRCLIB', '在 LRCLIB 上查找歌词', 'LRCLIB で歌詞を探す', '在 LRCLIB 上搜尋歌詞'),
    'Las letras son opcionales. Si activas esta opción se envían el título, artista, álbum y duración a LRCLIB. Opus usa 48 kHz.': ("Les paroles sont facultatives. Si activé, le titre, l'artiste, l'album et la durée sont envoyés à LRCLIB. Opus utilise 48 kHz.", 'Тексты песен необязательны. При включении название, исполнитель, альбом и длительность передаются в LRCLIB. Opus использует 48 кГц.', '歌词为可选项。启用后，歌曲名、艺术家、专辑和时长将发送至 LRCLIB。Opus 使用 48 kHz。', '歌詞は任意です。有効にすると、曲名、アーティスト、アルバム、再生時間が LRCLIB に送信されます。Opus は 48 kHz を使用します。', '歌詞為選用功能。啟用後，歌曲名稱、藝人、專輯及時長將傳送至 LRCLIB。Opus 使用 48 kHz。'),
    'Cancelar': ('Annuler', 'Отмена', '取消', 'キャンセル', '取消'),
    'Guardar': ('Enregistrer', 'Сохранить', '保存', '保存', '儲存'),
    'Cargando portada…': ('Chargement de la pochette…', 'Загрузка обложки…', '正在加载封面…', 'カバー画像を読み込み中…', '正在載入封面…'),
    'Cargando portada.': ('Chargement de la pochette.', 'Загрузка обложки.', '正在加载封面。', 'カバー画像を読み込み中。', '正在載入封面。'),
    'Consultando ficha pública': ('Recherche des métadonnées publiques', 'Поиск общедоступных метаданных', '正在查询公开元数据', '公開メタデータを検索中', '正在查詢公開中繼資料'),
    'Vista previa no disponible': ('Aperçu indisponible', 'Предпросмотр недоступен', '预览不可用', 'プレビューを利用できません', '預覽無法使用'),
    'Pulsa Analizar para reintentar': ('Cliquez sur Analyser pour réessayer', 'Нажмите «Анализировать», чтобы повторить попытку', '点击“分析”重试', '「分析」をクリックして再試行', '按一下「分析」重試'),
    'Pega un enlace de Spotify en el campo superior.': ('Collez un lien Spotify dans le champ ci-dessus.', 'Вставьте ссылку Spotify в поле выше.', '在上方字段中粘贴 Spotify 链接。', '上の欄に Spotify のリンクを貼り付けてください。', '在上方欄位中貼上 Spotify 連結。'),
    'Importar audio o vídeo': ('Importer un fichier audio ou vidéo', 'Импорт аудио или видео', '导入音频或视频', '音声または動画をインポート', '匯入音訊或影片'),
    'Multimedia (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)': ('Fichiers multimédias (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)', 'Медиафайлы (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)', '媒体文件 (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)', 'メディアファイル (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)', '媒體檔案 (*.mp3 *.m4a *.wav *.flac *.opus *.ogg *.mp4 *.mkv *.mov *.webm *.aac)'),
    'Leyendo archivos…': ('Lecture des fichiers…', 'Чтение файлов…', '正在读取文件…', 'ファイルを読み込み中…', '正在讀取檔案…'),
    'Leyendo archivos.': ('Lecture des fichiers.', 'Чтение файлов.', '正在读取文件。', 'ファイルを読み込み中。', '正在讀取檔案。'),
    'Consultando fichas públicas de Spotify…': ('Recherche des métadonnées publiques de Spotify…', 'Поиск общедоступных метаданных Spotify…', '正在查询 Spotify 公开元数据…', 'Spotify の公開メタデータを検索中…', '正在查詢 Spotify 公開中繼資料…'),
    'Consultando fichas públicas de Spotify.': ('Recherche des métadonnées publiques de Spotify.', 'Поиск общедоступных метаданных Spotify.', '正在查询 Spotify 公开元数据。', 'Spotify の公開メタデータを検索中。', '正在查詢 Spotify 公開中繼資料。'),
    'Pendiente': ('En attente', 'Ожидание', '待处理', '保留中', '待處理'),
    'Cola vacía. Los archivos guardados se conservan.': ('File vidée. Les fichiers enregistrés sont conservés.', 'Очередь очищена. Сохранённые файлы не удалены.', '队列已清空。已保存的文件将保留。', 'キューをクリアしました。保存済みファイルは保持されます。', '佇列已清空。已儲存的檔案會保留。'),
    'Deteniendo. Se esperará a que finalicen las solicitudes activas.': ('Arrêt en cours. Attente de la fin des requêtes actives.', 'Остановка. Ожидание завершения активных запросов.', '正在停止，等待当前请求完成。', '停止中。実行中のリクエストの完了を待っています。', '正在停止，等待目前的請求完成。'),
    'Detener': ('Arrêter', 'Остановить', '停止', '停止', '停止'),
    'Procesando la selección. Puedes detener la cola y retomarla después.': ('Traitement de la sélection. Vous pouvez interrompre la file et la reprendre plus tard.', 'Обработка выбранного. Очередь можно остановить и продолжить позже.', '正在处理所选歌曲。可以停止队列并稍后继续。', '選択項目を処理中です。キューは停止して後で再開できます。', '正在處理所選歌曲。可停止佇列並稍後繼續。'),
    'Detenida': ('Arrêté', 'Остановлено', '已停止', '停止済み', '已停止'),
    'Detenido': ('Arrêté', 'Остановлено', '已停止', '停止済み', '已停止'),
    'En cola': ("En file d'attente", 'В очереди', '已排队', 'キュー内', '已排入佇列'),
    'Esperando el cierre de los trabajos. Vuelve a cerrar al finalizar.': ('Attente de la fin des tâches. Fermez à nouveau une fois terminées.', 'Ожидание завершения задач. Закройте окно снова после завершения.', '正在等待任务结束。完成后请再次关闭。', 'タスクの完了を待っています。完了後にもう一度閉じてください。', '正在等待工作完成。完成後請再次關閉。'),
    'Buscando coincidencias…': ('Recherche des correspondances…', 'Поиск совпадений…', '正在查找匹配项…', '一致する項目を検索中…', '正在尋找相符項目…'),
    'Obteniendo audio…': ("Obtention de l'audio…", 'Получение аудио…', '正在获取音频…', '音声を取得中…', '正在取得音訊…'),
    'Recuperando datos…': ('Récupération des métadonnées…', 'Получение метаданных…', '正在恢复元数据…', 'メタデータを取得中…', '正在復原中繼資料…'),
    'Escribiendo etiquetas…': ('Écriture des tags…', 'Запись тегов…', '正在写入标签…', 'タグを書き込み中…', '正在寫入標籤…'),
    'Buscando portada y álbum…': ("Recherche de la pochette et de l'album…", 'Поиск обложки и альбома…', '正在搜索封面和专辑…', 'カバー画像とアルバムを検索中…', '正在搜尋封面與專輯…'),
    'Buscando coincidencias.': ('Recherche des correspondances.', 'Поиск совпадений.', '正在查找匹配项。', '一致する項目を検索中。', '正在尋找相符項目。'),
    'Obteniendo audio.': ("Obtention de l'audio.", 'Получение аудио.', '正在获取音频。', '音声を取得中。', '正在取得音訊。'),
    'Recuperando datos.': ('Récupération des métadonnées.', 'Получение метаданных.', '正在恢复元数据。', 'メタデータを取得中。', '正在復原中繼資料。'),
    'Escribiendo etiquetas.': ('Écriture des tags.', 'Запись тегов.', '正在写入标签。', 'タグを書き込み中。', '正在寫入標籤。'),
    'Buscando portada y álbum.': ("Recherche de la pochette et de l'album.", 'Поиск обложки и альбома.', '正在搜索封面和专辑。', 'カバー画像とアルバムを検索中。', '正在搜尋封面與專輯。'),
    'Guardada': ('Enregistré', 'Сохранено', '已保存', '保存済み', '已儲存'),
    'Ya guardada': ('Déjà enregistré', 'Уже сохранено', '已保存过', '既に保存済み', '已儲存過'),
    'Actualizada': ('Mis à jour', 'Обновлено', '已更新', '更新済み', '已更新'),
    'Sin coincidencia fiable de artista, título y duración.': ("Aucune correspondance fiable pour l'artiste, le titre et la durée.", 'Не найдено надёжное совпадение по исполнителю, названию и длительности.', '未找到艺术家、标题和时长的可靠匹配。', 'アーティスト、曲名、再生時間の確実な一致がありません。', '找不到藝人、標題及時長的可靠相符項目。'),
    'El proveedor limitó el acceso. Intenta más tarde.': ("Le fournisseur a limité l'accès. Réessayez plus tard.", 'Поставщик ограничил доступ. Попробуйте позже.', '服务提供商限制了访问。请稍后重试。', '提供元がアクセスを制限しました。後で再試行してください。', '服務供應商限制了存取。請稍後重試。'),
    'No se pudo obtener el audio.': ("Impossible d'obtenir l'audio.", 'Не удалось получить аудио.', '无法获取音频。', '音声を取得できませんでした。', '無法取得音訊。'),
    'Se descartó la coincidencia al verificar la grabación.': ("La correspondance a été rejetée lors de la vérification de l'enregistrement.", 'Совпадение отклонено при проверке записи.', '验证录音时已拒绝该匹配项。', '録音の検証時に一致項目が拒否されました。', '驗證錄音時已拒絕該相符項目。'),
    'Falta FFmpeg. Ejecuta INSTALAR.cmd en la carpeta extraída.': ('FFmpeg est manquant. Exécutez INSTALAR.cmd dans le dossier extrait.', 'FFmpeg отсутствует. Запустите INSTALAR.cmd в распакованной папке.', '缺少 FFmpeg。请在解压的文件夹中运行 INSTALAR.cmd。', 'FFmpeg が見つかりません。展開したフォルダーの INSTALAR.cmd を実行してください。', '缺少 FFmpeg。請在解壓縮的資料夾中執行 INSTALAR.cmd。'),
    'Falta FFmpeg. Abre INSTALAR.cmd para instalar las dependencias.': ('FFmpeg est manquant. Ouvrez INSTALAR.cmd pour installer les dépendances.', 'FFmpeg отсутствует. Откройте INSTALAR.cmd для установки зависимостей.', '缺少 FFmpeg。请打开 INSTALAR.cmd 安装依赖项。', 'FFmpeg が見つかりません。INSTALAR.cmd を開いて依存関係をインストールしてください。', '缺少 FFmpeg。請開啟 INSTALAR.cmd 安裝相依項目。'),
    'Conversión fallida.': ('Échec de la conversion.', 'Ошибка преобразования.', '转换失败。', '変換に失敗しました。', '轉換失敗。'),
    'El archivo cambió durante la revisión. Se conservó tu versión.': ('Le fichier a changé pendant la vérification. Votre version a été conservée.', 'Файл изменился во время проверки. Ваша версия сохранена.', '文件在验证期间发生了变化。已保留您的版本。', '確認中にファイルが変更されました。元のバージョンは保持されました。', '檔案在驗證期間發生變更。已保留您的版本。'),
    'Registro modificado. Se conserva el original.': ("Enregistrement modifié. L'original a été conservé.", 'Запись изменена. Оригинал сохранён.', '记录已修改。已保留原文件。', '記録が変更されました。元のファイルは保持されました。', '紀錄已修改。已保留原始檔案。'),
    'Duración inesperada del archivo descargado. Se descarta la copia.': ('Durée inattendue du fichier téléchargé. La copie a été rejetée.', 'Неожиданная длительность загруженного файла. Копия отклонена.', '下载文件的时长异常。已丢弃副本。', 'ダウンロードしたファイルの再生時間が予期しない値でした。コピーを破棄しました。', '下載檔案的時長異常。已捨棄副本。'),
    'Demasiados archivos con el mismo nombre.': ('Trop de fichiers portent le même nom.', 'Слишком много файлов с одинаковым именем.', '同名文件过多。', '同じ名前のファイルが多すぎます。', '同名檔案過多。'),
    'Usa un enlace de open.spotify.com o una URI spotify:': ('Utilisez un lien open.spotify.com ou une URI spotify:', 'Используйте ссылку open.spotify.com или URI spotify:', '请使用 open.spotify.com 链接或 spotify: URI。', 'open.spotify.com のリンクまたは spotify: URI を使用してください。', '請使用 open.spotify.com 連結或 spotify: URI。'),
    'Se espera una canción, un álbum o una playlist.': ('Un titre, un album ou une playlist est requis.', 'Требуется трек, альбом или плейлист.', '需要歌曲、专辑或播放列表。', '曲、アルバム、またはプレイリストが必要です。', '需要歌曲、專輯或播放清單。'),
    'La respuesta supera el límite de tamaño.': ('La réponse dépasse la taille maximale.', 'Размер ответа превышает допустимый предел.', '响应超过大小限制。', '応答がサイズ制限を超えています。', '回應超過大小限制。'),
    'Spotify no devolvió una ficha pública. Comprueba el enlace o la privacidad.': ("Spotify n'a pas renvoyé de métadonnées publiques. Vérifiez le lien ou la confidentialité.", 'Spotify не вернул общедоступные метаданные. Проверьте ссылку или настройки конфиденциальности.', 'Spotify 未返回公开元数据。请检查链接或隐私设置。', 'Spotify から公開メタデータが取得できませんでした。リンクまたは公開設定を確認してください。', 'Spotify 未傳回公開中繼資料。請檢查連結或隱私設定。'),
    'La estructura de Spotify cambió o el contenido no está disponible.': ('La structure de Spotify a changé ou le contenu est indisponible.', 'Структура Spotify изменилась или содержимое недоступно.', 'Spotify 的结构已变化，或内容不可用。', 'Spotify の構造が変わったか、コンテンツを利用できません。', 'Spotify 的結構已變更，或內容無法使用。'),
    'No se pudo identificar el contenido.': ("Impossible d'identifier le contenu.", 'Не удалось определить содержимое.', '无法识别内容。', 'コンテンツを特定できませんでした。', '無法識別內容。'),
    'No hay canciones públicas identificables en este enlace.': ('Aucun titre public identifiable dans ce lien.', 'По этой ссылке нет распознаваемых общедоступных треков.', '此链接中没有可识别的公开歌曲。', 'このリンクに特定可能な公開曲はありません。', '此連結中沒有可識別的公開歌曲。'),
    'La ficha puede estar incompleta. Solo se incluyen las pistas visibles.': ('Les métadonnées peuvent être incomplètes. Seuls les titres visibles sont inclus.', 'Метаданные могут быть неполными. Включены только видимые треки.', '元数据可能不完整。仅包含可见歌曲。', 'メタデータが不完全な可能性があります。表示されている曲のみが含まれます。', '中繼資料可能不完整。僅包含可見歌曲。'),
    'El archivo no existe.': ("Le fichier n'existe pas.", 'Файл не существует.', '文件不存在。', 'ファイルが存在しません。', '檔案不存在。'),
    'No hay audio reconocible para etiquetar.': ('Aucun audio reconnaissable à étiqueter.', 'Нет распознаваемого аудио для тегирования.', '没有可识别的音频可添加标签。', 'タグを付けられる音声が認識できません。', '沒有可識別的音訊可加入標籤。'),
    'Idioma': ('Langue', 'Язык', '语言', '言語', '語言'),
    'Idioma de la aplicación': ("Langue de l'application", 'Язык приложения', '应用语言', 'アプリの言語', '應用程式語言'),
    'Buscar actualizaciones': ('Rechercher des mises à jour', 'Проверить обновления', '检查更新', '更新を確認', '檢查更新'),
    'Comprobar al iniciar': ('Vérifier au démarrage', 'Проверять при запуске', '启动时检查', '起動時に確認', '啟動時檢查'),
    'Comprobar actualizaciones al iniciar': ('Rechercher des mises à jour au démarrage', 'Проверять обновления при запуске', '启动时检查更新', '起動時に更新を確認', '啟動時檢查更新'),
    'Buscando actualizaciones…': ('Recherche de mises à jour…', 'Проверка обновлений…', '正在检查更新…', '更新を確認中…', '正在檢查更新…'),
    'Buscando actualizaciones...': ('Recherche de mises à jour...', 'Проверка обновлений...', '正在检查更新...', '更新を確認中...', '正在檢查更新...'),
    'No hay actualizaciones disponibles.': ('Aucune mise à jour disponible.', 'Обновлений нет.', '没有可用更新。', '利用できる更新はありません。', '沒有可用更新。'),
    'No se pudo comprobar la actualización.': ('Impossible de rechercher les mises à jour.', 'Не удалось проверить обновления.', '无法检查更新。', '更新を確認できませんでした。', '無法檢查更新。'),
    'Nueva versión disponible': ('Nouvelle version disponible', 'Доступна новая версия', '有新版本可用', '新しいバージョンがあります', '有新版本可用'),
    'Cambios de la versión': ('Notes de version', 'Примечания к выпуску', '版本说明', 'リリースノート', '版本說明'),
    'Ver cambios': ('Voir les changements', 'Посмотреть изменения', '查看更改', '変更内容を表示', '檢視變更'),
    'Abrir publicación oficial': ('Ouvrir la publication officielle', 'Открыть официальный выпуск', '打开官方版本页面', '公式リリースを開く', '開啟官方版本頁面'),
    'Cerrar': ('Fermer', 'Закрыть', '关闭', '閉じる', '關閉'),
    'No hay notas de la versión.': ('Aucune note de version disponible.', 'Примечания к выпуску отсутствуют.', '没有版本说明。', 'リリースノートがありません。', '沒有版本說明。'),
    'Versión actual: {current}\nNueva versión: {version}': ('Version actuelle : {current}\nNouvelle version : {version}', 'Текущая версия: {current}\nНовая версия: {version}', '当前版本：{current}\n新版本：{version}', '現在のバージョン: {current}\n新しいバージョン: {version}', '目前版本：{current}\n新版本：{version}'),
    'Actualizaciones': ('Mises à jour', 'Обновления', '更新', '更新', '更新'),
    'Actualización disponible': ('Mise à jour disponible', 'Доступно обновление', '有可用更新', '更新があります', '有可用更新'),
    'Ya tienes la versión más reciente.': ('Vous disposez de la dernière version.', 'У вас последняя версия.', '您已使用最新版本。', '最新バージョンを使用しています。', '您已使用最新版本。'),
    'No se descargan ni instalan actualizaciones automáticamente.': ('Les mises à jour ne sont ni téléchargées ni installées automatiquement.', 'Обновления не скачиваются и не устанавливаются автоматически.', '不会自动下载或安装更新。', '更新は自動的にダウンロードまたはインストールされません。', '不會自動下載或安裝更新。'),
}
assert _EXTRA.keys() == _MESSAGES.keys()
_MESSAGES = {key: values + _EXTRA[key] for key, values in _MESSAGES.items()}
del _EXTRA

# Strict anchored patterns: substitute only application-owned status templates.
_PATTERNS = (
    (r'Guardar \((\d+)\)', 'Save ({0})', 'Salvar ({0})'),
    (r'COLA   /   (\d+) DE (\d+)', 'QUEUE   /   {0} OF {1}', 'FILA   /   {0} DE {1}'),
    (r'Guardar selección \((\d+)\)', 'Save selection ({0})', 'Salvar seleção ({0})'),
    (r'(\d+) elementos omitidos sin información de canción\.', '{0} items omitted without track metadata.', '{0} itens omitidos sem dados de faixa.'),
    (r'Descargando · (\d{1,3}) %', 'Downloading · {0} %', 'Baixando · {0} %'),
    (r'Convirtiendo a (MP3|M4A|Opus|FLAC|WAV)([…\.])', 'Converting to {0}{1}', 'Convertendo para {0}{1}'),
    (r'El servicio respondió con HTTP (\d{3})\. Revisa el acceso o inténtalo más tarde\.',
     'The service returned HTTP {0}. Check access or try again later.',
     'O serviço retornou HTTP {0}. Verifique o acesso ou tente mais tarde.'),
    (r'No se pudo verificar el certificado HTTPS de ([^\s]+)\. Comprueba fecha y certificados de Windows\.',
     'Could not verify the HTTPS certificate for {0}. Check the Windows date and certificates.',
     'Não foi possível verificar o certificado HTTPS de {0}. Verifique a data e os certificados do Windows.'),
    (r'No se pudo resolver el DNS de ([^\s]+)\.',
     'Could not resolve DNS for {0}.', 'Não foi possível resolver o DNS de {0}.'),
    (r'Tiempo de espera agotado al consultar ([^\s]+)\.',
     'Request to {0} timed out.', 'O tempo limite da consulta a {0} foi atingido.'),
    (r'Error de conexión HTTPS con ([^\s]+): ([A-Za-z_][A-Za-z0-9_]*)\.',
     'HTTPS connection error with {0}: {1}.', 'Erro de conexão HTTPS com {0}: {1}.'),
    (r'Versión actual: ([0-9.]+)\nNueva versión: ([0-9.]+)',
     'Current version: {0}\nNew version: {1}', 'Versão atual: {0}\nNova versão: {1}'),
)
_PATTERN_EXTRA = (
    ('Enregistrer ({0})', 'Сохранить ({0})', '保存 ({0})', '保存 ({0})', '儲存 ({0})'),
    ('FILE   /   {0} SUR {1}', 'ОЧЕРЕДЬ   /   {0} ИЗ {1}', '队列   /   {0} / {1}', 'キュー   /   {0} / {1}', '佇列   /   {0} / {1}'),
    ('Enregistrer la sélection ({0})', 'Сохранить выбранное ({0})', '保存所选 ({0})', '選択項目を保存 ({0})', '儲存所選 ({0})'),
    ('{0} éléments omis sans métadonnées de titre.', 'Пропущено элементов без метаданных трека: {0}.', '已跳过 {0} 个没有歌曲信息的项目。', '曲情報のない {0} 件をスキップしました。', '已略過 {0} 個沒有歌曲資訊的項目。'),
    ('Téléchargement · {0} %', 'Загрузка · {0} %', '正在下载 · {0} %', 'ダウンロード中 · {0} %', '正在下載 · {0} %'),
    ('Conversion en {0}{1}', 'Преобразование в {0}{1}', '正在转换为 {0}{1}', '{0} に変換中{1}', '正在轉換為 {0}{1}'),
    ("Le service a renvoyé HTTP {0}. Vérifiez l'accès ou réessayez plus tard.", 'Сервис вернул HTTP {0}. Проверьте доступ или повторите попытку позже.', '服务返回 HTTP {0}。请检查访问权限或稍后重试。', 'サービスが HTTP {0} を返しました。アクセスを確認するか後で再試行してください。', '服務傳回 HTTP {0}。請檢查存取權限或稍後重試。'),
    ('Impossible de vérifier le certificat HTTPS de {0}. Vérifiez la date et les certificats de Windows.', 'Не удалось проверить сертификат HTTPS для {0}. Проверьте дату и сертификаты Windows.', '无法验证 {0} 的 HTTPS 证书。请检查 Windows 的日期和证书。', '{0} の HTTPS 証明書を検証できませんでした。Windows の日付と証明書を確認してください。', '無法驗證 {0} 的 HTTPS 憑證。請檢查 Windows 的日期及憑證。'),
    ('Impossible de résoudre le DNS de {0}.', 'Не удалось разрешить DNS для {0}.', '无法解析 {0} 的 DNS。', '{0} の DNS を解決できませんでした。', '無法解析 {0} 的 DNS。'),
    ("Délai d'attente dépassé pour {0}.", 'Истекло время ожидания запроса к {0}.', '查询 {0} 超时。', '{0} への問い合わせがタイムアウトしました。', '查詢 {0} 逾時。'),
    ('Erreur de connexion HTTPS avec {0} : {1}.', 'Ошибка подключения HTTPS к {0}: {1}.', '与 {0} 的 HTTPS 连接出错：{1}。', '{0} との HTTPS 接続エラー: {1}。', '與 {0} 的 HTTPS 連線錯誤：{1}。'),
    ('Version actuelle : {0}\nNouvelle version : {1}', 'Текущая версия: {0}\nНовая версия: {1}', '当前版本：{0}\n新版本：{1}', '現在のバージョン: {0}\n新しいバージョン: {1}', '目前版本：{0}\n新版本：{1}'),
)
assert len(_PATTERN_EXTRA) == len(_PATTERNS)
_PATTERNS = tuple((re.compile(pattern), (en, pt, *extra)) for (pattern, en, pt), extra in zip(_PATTERNS, _PATTERN_EXTRA))
del _PATTERN_EXTRA

_MISSING = {
    'portada': ('cover art', 'capa'), 'álbum': ('album', 'álbum'),
    'año': ('year', 'ano'), 'letra': ('lyrics', 'letra'),
}
_MISSING_EXTRA = {"portada":["pochette","обложка","封面","カバー画像","封面"],"álbum":["album","альбом","专辑","アルバム","專輯"],"año":["année","год","年份","年","年份"],"letra":["paroles","текст песни","歌词","歌詞","歌詞"]}
_MISSING = {key: values + tuple(_MISSING_EXTRA[key]) for key, values in _MISSING.items()}
del _MISSING_EXTRA
_FIELDS = {
    **_MISSING,
    'titulo': ('title', 'título'), 'artista': ('artist', 'artista'),
    'disco': ('album', 'álbum'), 'anio': ('year', 'ano'),
    'artista_album': ('album artist', 'artista do álbum'),
    'genero': ('genre', 'gênero'), 'compositor': ('composer', 'compositor'),
    'copyright': ('copyright', 'direitos autorais'), 'isrc': ('ISRC', 'ISRC'),
    'volumen': ('disc number', 'número do disco'), 'pista': ('track number', 'número da faixa'),
    'enlace_origen': ('source link', 'link de origem'), 'comentario': ('comment', 'comentário'),
    'duración': ('duration', 'duração'),
}

_FIELD_EXTRA = {"titulo":["titre","название","标题","タイトル","標題"],"artista":["artiste","исполнитель","艺术家","アーティスト","藝人"],"disco":["album","альбом","专辑","アルバム","專輯"],"anio":["année","год","年份","年","年份"],"artista_album":["artiste de l'album","исполнитель альбома","专辑艺术家","アルバムアーティスト","專輯藝人"],"genero":["genre","жанр","流派","ジャンル","曲風"],"compositor":["compositeur","композитор","作曲家","作曲者","作曲家"],"copyright":["droits d'auteur","авторские права","版权","著作権","版權"],"isrc":["ISRC","ISRC","ISRC","ISRC","ISRC"],"volumen":["numéro de disque","номер диска","光盘编号","ディスク番号","光碟編號"],"pista":["numéro de titre","номер трека","歌曲编号","トラック番号","歌曲編號"],"enlace_origen":["lien source","ссылка на источник","来源链接","ソースリンク","來源連結"],"comentario":["commentaire","комментарий","备注","コメント","備註"],"duración":["durée","длительность","时长","再生時間","時長"]}
_FIELDS.update({key: _FIELDS[key] + tuple(extra) for key, extra in _FIELD_EXTRA.items()})
del _FIELD_EXTRA

_TRANSLATED_LANGS = tuple(code for code, _ in LANGS if code != 'es')

def tr(text: str, lang: str = 'es') -> str:
    """Localize a known display message; keep data/opaque diagnostics unchanged."""
    if lang not in _TRANSLATED_LANGS:
        return text
    idx = _TRANSLATED_LANGS.index(lang)
    if text in _MESSAGES:
        return _MESSAGES[text][idx]
    for pattern, variants in _PATTERNS:
        match = pattern.fullmatch(text)
        if match:
            return variants[idx].format(*match.groups())

    # Compound aggregate status, preserving opaque trailing diagnostics and line breaks.
    new_count = re.fullmatch(r'Pistas nuevas: (\d+)\.(?: (.*))?', text, flags=re.S)
    if new_count:
        # A label plus count avoids incorrect singular/plural in each locale.
        head=('New tracks: {}.','Novas faixas: {}.','Nouveaux titres : {}.','Новые треки: {}.','新增歌曲：{} 首。','新しい曲: {} 件。','新增歌曲：{} 首。')[idx].format(new_count[1])
        return head + (' '+tr(new_count[2],lang) if new_count[2] else '')
    match = re.fullmatch(r'(\d+) pistas nuevas\.(?: (.*))?', text, flags=re.S)
    if match:
        head = ('{} new tracks.', '{} novas faixas.', '{} nouveaux titres.', 'Новых треков: {}.', '{} 首新歌曲。', '新しい曲: {} 件。', '{} 首新歌曲。')[idx].format(match[1])
        return head + (' ' + tr(match[2], lang) if match[2] else '')
    match = re.fullmatch(r'(\d+) de (\d+) guardadas\.(?: (\d+) con datos pendientes\.)? Pasa el cursor por el estado para ver detalles\.', text)
    if match:
        head = ('{0} of {1} saved.', '{0} de {1} salvas.', '{0} sur {1} enregistrés.', 'Сохранено {0} из {1}.', '已保存 {0}/{1} 首。', '{1} 件中 {0} 件を保存しました。', '已儲存 {0}/{1} 首。')[idx].format(match[1], match[2])
        if match[3]:
            head += (' {} with incomplete metadata.', ' {} com dados pendentes.', ' {} avec des métadonnées incomplètes.', ' Неполные метаданные: {}.', ' {} 首元数据不完整。', ' {} 件のメタデータが不完全です。', ' {} 首中繼資料不完整。')[idx].format(match[3])
        return head + (' Hover over the status for details.', ' Passe o cursor sobre o status para ver detalhes.', ' Survolez l’état pour voir les détails.', ' Наведите курсор на статус для просмотра подробностей.', ' 将鼠标悬停在状态上查看详情。', ' 状態にマウスを合わせると詳細が表示されます。', ' 將滑鼠移至狀態上以檢視詳細資料。')[idx]

    # Missing tags use a closed vocabulary; never translate arbitrary suffix data.
    match = re.fullmatch(r'(Guardada|Ya guardada|Actualizada) · sin (.+)', text)
    if match:
        fields = match[2].split(', ')
        if all(field in _MISSING for field in fields):
            return tr(match[1], lang) + (' · missing ', ' · sem ', ' · manquant : ', ' · отсутствует: ', ' · 缺少：', ' · 不足: ', ' · 缺少：')[idx] + ', '.join(_MISSING[field][idx] for field in fields)

    # Translate an exact known error prefix, preserving the raw OS/library diagnostic.
    for prefix in ('Error · ', 'No se pudo obtener el audio. ', 'Conversión fallida. '):
        if text.startswith(prefix):
            if prefix == 'Error · ':
                return ('Error · ', 'Erro · ', 'Erreur · ', 'Ошибка · ', '错误 · ', 'エラー · ', '錯誤 · ')[idx] + tr(text[len(prefix):], lang)
            return tr(prefix.rstrip(), lang) + ' ' + text[len(prefix):]
    verify_prefix = 'No se pudo verificar '
    if text.startswith(verify_prefix):
        fields = text[len(verify_prefix):].split(', ')
        if all(field in _FIELDS for field in fields):
            return ('Could not verify ', 'Não foi possível verificar ', 'Impossible de vérifier : ', 'Не удалось проверить: ', '无法验证：', '検証できませんでした: ', '無法驗證：')[idx] + ', '.join(_FIELDS[field][idx] for field in fields)
    # Spotify catalogo emits both warnings as a single entry in some cases.
    warning = 'La ficha puede estar incompleta. Solo se incluyen las pistas visibles.'
    if text.startswith(warning + ' '):
        return tr(warning, lang) + ' ' + tr(text[len(warning) + 1:], lang)
    # Tooltips may concatenate multiple independent warning/error lines.
    if '\n' in text:
        return '\n'.join(tr(line, lang) for line in text.split('\n'))
    return text

