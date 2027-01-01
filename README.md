# SpoMusic 0.2.1.6

[Español](README.md) · [English](README.en.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

![SpoMusic](art/word.png)

Aplicación de escritorio independiente de FaelWTF para Windows. Esta publicación conserva el código de la versión de la emisora (versión con corrección de red/HTTPS), sus recursos gráficos y las pruebas disponibles.

## Idiomas y actualizaciones / Languages & updates / Idiomas e atualizações

Español (predeterminado), English, Português (Brasil), Français, Русский, 简体中文, 繁體中文 y 日本語. El selector conserva el idioma elegido y no modifica archivos ni nombres de canciones. En Ajustes puedes comprobar novedades manualmente, o desactivar la consulta al iniciar. El programa consulta únicamente el release estable oficial de GitHub, muestra las notas como texto plano y abre el enlace oficial si lo solicitas; no descarga ni ejecuta actualizaciones automáticamente. [Historial de cambios](CHANGELOG.md).

Choose any of the eight available languages. Your choice is saved. In Settings, check for updates manually or disable checks at startup. Only the official GitHub release is queried; release notes are plain text, and opening the release page requires your choice. No automatic binary download or execution.

Escolha um dos oito idiomas disponíveis. A escolha fica salva. Em Configurações, verifique atualizações manualmente ou desative a verificação ao iniciar. Apenas a versão oficial do GitHub é consultada; as notas são texto simples, e a página oficial só é aberta por escolha do usuário. Nenhum binário é baixado ou executado automaticamente.

## Funciones

- Interfaz grafito/violeta, selección de pistas, metadatos y vista previa de carátulas.
- Conversión y etiquetado de audio local (MP3, M4A, Opus, FLAC y WAV), registro de archivos y respaldo de etiquetas.
- Consulta de fichas públicas de Spotify y opción de usar fuentes permitidas. El motor conserva la validación HTTPS y la comprobación de coincidencias.

**Uso responsable:** utiliza exclusivamente archivos propios, de dominio público o para los que dispongas de autorización de descarga y conversión, y respeta las condiciones de cada plataforma. El acceso a metadatos no otorga derechos sobre las grabaciones, portadas ni letras. La aplicación no es un servicio de Spotify ni de YouTube.

## Instalador para Windows

[Descargar SpoMusic-Setup-0.2.1.6.exe](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6.exe). Instalador online para Windows x64: ~145 MB de descarga y 650 MB libres. No necesita administrador ni Python previo. Elige una carpeta local escribible; se crea dentro la subcarpeta SpoMusic (ruta total máxima de 80 caracteres). Accesos opcionales y desinstalador por manifiesto.

**No firmado digitalmente.** Comprueba [SHA256SUMS.txt](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SHA256SUMS.txt); no desactives la protección de Windows. [Fuentes y compilación del instalador](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.6/SpoMusic-Setup-0.2.1.6-fuentes.zip). No contiene binarios de terceros; las dependencias se obtienen de sus sitios oficiales con huellas verificadas.

### Actualizar sin perder datos / Safe upgrade / Atualização segura

1. Guarda tus trabajos, cierra SpoMusic y haz copia de la carpeta de música/datos. Descarga el instalador oficial y verifica su SHA-256.
2. Si 0.2.1.5 estaba instalado, desinstálalo desde Aplicaciones instaladas de Windows. La desinstalación conserva las preferencias locales y archivos nuevos o modificados. No borres carpetas residuales.
3. Ejecuta el nuevo instalador. Si la ruta anterior conserva archivos, selecciona otra carpeta padre. No se sobreescriben archivos existentes. La configuración se guarda bajo el mismo identificador local; abre y comprueba la nueva versión.

Close the app, back up your own files, verify the official installer checksum, uninstall the old version from Windows Installed Apps, and install the new version to a clean writable folder. If the old folder contains preserved files, leave it intact and choose another parent. Preferences remain under the same local settings identifier.

Feche o aplicativo, faça backup dos seus arquivos, verifique a soma do instalador oficial, desinstale a versão anterior em Aplicativos instalados do Windows e instale a nova em uma pasta gravável e limpa. Se a pasta anterior contiver arquivos preservados, mantenha-a e escolha outra pasta pai. As preferências mantêm o mesmo identificador local.

## Ejecutar desde el código fuente

Windows x64; Python 3.11 o posterior. En PowerShell, dentro del repositorio:

    python -m venv .entorno
    .\.entorno\Scripts\python.exe -m pip install -r requirements.lock.txt
    .\.entorno\Scripts\python.exe consola.py diagnostico
    .\.entorno\Scripts\python.exe fael.py

También puedes usar INSTALAR.cmd (instalación con rangos de versiones) y ABRIR.cmd. El entorno está separado de instalaciones anteriores; no hay que iniciar sesión en Spotify ni proporcionar credenciales. La selección de destino y preferencias se guardan localmente. Los archivos locales no se suben.

## Pruebas y compilación

    $env:QT_QPA_PLATFORM = "offscreen"
    .\.entorno\Scripts\python.exe -B -m unittest -v
    .\.entorno\Scripts\python.exe -m pip install -r requirements-build.txt
    .\.entorno\Scripts\python.exe -m PyInstaller --clean --noconfirm SpoMusic.spec

Verificación de la versión anterior 0.2.1.5: 31/31 pruebas locales aprobadas en Windows el 31 de diciembre de 2026. La versión 0.2.1.6 pasó 62/62 pruebas automatizadas en Windows, incluida la comprobación de los 8 idiomas, estados, ajustes, persistencia y avisos de actualización. Se verificaron también los diálogos con renderizado nativo de Windows.

Las pruebas usan fichas de ejemplo, audio WAV sintético, simulaciones de red y archivos temporales. No se descargan canciones para las pruebas.

El 27 de diciembre de 2026 se construyó la versión 0.2.1.5 con Python 3.15.2 y PyInstaller 6.22.3. Para este repositorio solo se adaptaron las rutas de empaquetado y lanzadores a una ubicación independiente y se simplificaron exclusivamente las cadenas visibles de nombre/versión, sin cambiar la funcionalidad. Los recursos gráficos y la configuración interna se conservaron. El manifiesto SOURCE_SHA256.txt permite comprobar los archivos de la rama main, incluida esta documentación. La etiqueta v0.2.1.6 y los archivos de su release conservan las fuentes y huellas exactas de la compilación publicada. La documentación localizada se mantiene en main.

**Distribución:** el repositorio contiene código fuente. El instalador online se publica por separado, sin binarios de dependencias externas; el ejecutable anterior con dependencias empaquetadas no se distribuye. Los servicios externos y sus interfaces pueden cambiar; la versión preservada no implica garantía de funcionamiento futuro.

## Licencia y autoría

Copyright (C) 2026 FaelWTF (Rafael Teherán García). Código propio e identidad visual de SpoMusic bajo **GPL-3.0-only**. Esta licencia no concede derechos sobre las marcas de terceros. Véase [LICENSE](LICENSE) y [avisos de terceros](THIRD_PARTY_NOTICES.md). Los componentes de terceros mantienen sus licencias originales; no se atribuyen a FaelWTF.

Este proyecto se desarrolla de manera independiente y no requiere Sunnify.

## Contacto

Los usos permitidos por GPL-3.0-only no requieren autorizacion adicional. Para solicitudes fuera del alcance de la licencia, permisos especiales o consultas sobre la identidad visual de SpoMusic, escribe a **bmw16bmx@gmail.com**.

## Reportar errores

- Abre un reporte en [GitHub Issues](https://github.com/fael001/SpoMusic/issues) con la versión de SpoMusic, sistema operativo, pasos para reproducir el problema y mensaje de error. No publiques contraseñas, credenciales, rutas privadas ni datos personales.
- Si el reporte contiene detalles sensibles, elimínalos antes de compartirlos o escribe de forma privada a **bmw16bmx@gmail.com**.
