# SpoMusic 0.2.1.5

![SpoMusic](art/word.png)

Aplicación de escritorio independiente de FaelWTF para Windows. Esta publicación conserva el código de la versión de la emisora (versión con corrección de red/HTTPS), sus recursos gráficos y las pruebas disponibles.

## Funciones

- Interfaz grafito/violeta, selección de pistas, metadatos y vista previa de carátulas.
- Conversión y etiquetado de audio local (MP3, M4A, Opus, FLAC y WAV), registro de archivos y respaldo de etiquetas.
- Consulta de fichas públicas de Spotify y opción de usar fuentes permitidas. El motor conserva la validación HTTPS y la comprobación de coincidencias.

**Uso responsable:** utiliza exclusivamente archivos propios, de dominio público o para los que dispongas de autorización de descarga y conversión, y respeta las condiciones de cada plataforma. El acceso a metadatos no otorga derechos sobre las grabaciones, portadas ni letras. La aplicación no es un servicio de Spotify ni de YouTube.

## Instalar en Windows

Descarga [SpoMusic-Setup-0.2.1.5.exe](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.5/SpoMusic-Setup-0.2.1.5.exe). Instalador online para Windows x64 (descarga aproximada: 145 MB; se requieren 650 MB libres). No necesitas Python previo ni permisos de administrador. Puedes seleccionar una carpeta local escribible: se crea dentro una carpeta SpoMusic (ruta total de hasta 80 caracteres); los accesos directos de escritorio e Inicio son opcionales. Se desinstala desde Aplicaciones instaladas, conservando archivos nuevos o modificados y preferencias.

**No firmado digitalmente.** Comprueba [SHA256SUMS.txt](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.5/SHA256SUMS.txt). Descarga solamente desde este repositorio y no desactives la protección de Windows. Las dependencias se descargan directamente desde sus sitios oficiales y conservan sus licencias; no hay binarios de terceros en el instalador. [Fuentes correspondientes y documentación de compilación del instalador](https://github.com/fael001/SpoMusic/releases/download/v0.2.1.5/SpoMusic-Setup-0.2.1.5-fuentes.zip).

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

Verificacion previa a publicar: 31/31 pruebas locales aprobadas en Windows el 31 de diciembre de 2026.

Las pruebas usan fichas de ejemplo, audio WAV sintético, simulaciones de red y archivos temporales. No se descargan canciones para las pruebas.

El 27 de diciembre de 2026 se construyó la versión 0.2.1.5 con Python 3.15.2 y PyInstaller 6.22.3. Para este repositorio solo se adaptaron las rutas de empaquetado y lanzadores a una ubicación independiente y se simplificaron exclusivamente las cadenas visibles de nombre/versión, sin cambiar la funcionalidad. Los recursos gráficos y la configuración interna se conservaron. El manifiesto SOURCE_SHA256.txt permite comprobar esos archivos.

**Distribución:** el árbol de este repositorio y su ZIP original siguen siendo de código fuente. El instalador online se distribuye aparte en Releases, sin binarios de dependencias externas; no se publica el ejecutable previo con dependencias empaquetadas. Los servicios externos y sus interfaces pueden cambiar; la versión preservada no implica garantía de funcionamiento futuro.

## Licencia y autoría

Copyright (C) 2026 FaelWTF (Rafael Teherán García). Código propio e identidad visual de SpoMusic bajo **GPL-3.0-only**. Esta licencia no concede derechos sobre las marcas de terceros. Véase [LICENSE](LICENSE) y [avisos de terceros](THIRD_PARTY_NOTICES.md). Los componentes de terceros mantienen sus licencias originales; no se atribuyen a FaelWTF.

Este proyecto se desarrolla de manera independiente y no requiere Sunnify.

## Contacto

Los usos permitidos por GPL-3.0-only no requieren autorizacion adicional. Para solicitudes fuera del alcance de la licencia, permisos especiales o consultas sobre la identidad visual de SpoMusic, escribe a **bmw16bmx@gmail.com**.

## Reportar errores

- Abre un reporte en [GitHub Issues](https://github.com/fael001/SpoMusic/issues) con la versión de SpoMusic, sistema operativo, pasos para reproducir el problema y mensaje de error. No publiques contraseñas, credenciales, rutas privadas ni datos personales.
- Si el reporte contiene detalles sensibles, elimínalos antes de compartirlos o escribe de forma privada a **bmw16bmx@gmail.com**.
