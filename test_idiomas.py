"""Offline localization regression tests; no UI/transport/third-party data."""
import unittest
from idiomas import LANGS, tr

class IdiomasTests(unittest.TestCase):
    def test_languages(self):
        self.assertEqual(LANGS, (('es','Español'), ('en','English'), ('pt-BR','Português (Brasil)'), ('fr','Français'), ('ru','Русский'), ('zh-CN','简体中文'), ('ja','日本語'), ('zh-TW','繁體中文')))

    def test_ui(self):
        self.assertEqual(tr('⚙  Ajustes','en'), '⚙  Settings')
        self.assertEqual(tr('Guardar selección','pt-BR'), 'Salvar seleção')
        self.assertEqual(tr('02  /  VISTA PREVIA','pt-BR'), '02  /  PRÉVIA')
        self.assertEqual(tr('Idioma','en'), 'Language')
        self.assertEqual(tr('Buscar actualizaciones','en'), 'Check for updates')
        self.assertEqual(tr('Cambios de la versión','pt-BR'), 'Notas da versão')
        self.assertEqual(tr('Multimedia','fr'),'Fichiers multimédias')
        self.assertEqual(tr('Buscando actualizaciones.','ru'),'Проверка обновлений.')

    def test_es_default_and_unknown_locale(self):
        self.assertEqual(tr('Guardar selección'), 'Guardar selección')
        self.assertEqual(tr('Guardar selección','xx'), 'Guardar selección')
        self.assertEqual(tr('Guardada · sin portada','es'),'Guardada · sin portada')

    def test_unknown_strings_unchanged(self):
        for value in (r'C:\Audio\Pendiente.wav','Un título desconocido','123 ABC','<b>data</b>', 'MP3', '48000'):
            for lang in ('es','en','pt-BR'):
                self.assertEqual(tr(value,lang),value)

    def test_aggregate(self):
        self.assertEqual(tr('COLA   /   2 DE 7','en'),'QUEUE   /   2 OF 7')
        self.assertEqual(tr('Guardar selección (2)','pt-BR'),'Salvar seleção (2)')
        self.assertEqual(tr('Guardar (2)','fr'),'Enregistrer (2)')
        self.assertEqual(tr('Guardar (2)','ru'),'Сохранить (2)')
        self.assertEqual(tr('Guardar (2)','zh-CN'),'保存 (2)')
        self.assertEqual(tr('Guardar (2)','zh-TW'),'儲存 (2)')
        self.assertEqual(tr('5 pistas nuevas. El archivo no existe.','en'),'5 new tracks. The file does not exist.')
        self.assertEqual(tr('1 de 2 guardadas. 1 con datos pendientes. Pasa el cursor por el estado para ver detalles.','en'),
                         '1 of 2 saved. 1 with incomplete metadata. Hover over the status for details.')
        self.assertEqual(tr('1 de 1 guardadas. Pasa el cursor por el estado para ver detalles.','pt-BR'),
                         '1 de 1 salvas. Passe o cursor sobre o status para ver detalhes.')

    def test_progress(self):
        self.assertEqual(tr('Descargando · 47 %','en'),'Downloading · 47 %')
        self.assertEqual(tr('Convirtiendo a WAV…','pt-BR'),'Convertendo para WAV…')
        self.assertEqual(tr('Convirtiendo a MP3.','en'),'Converting to MP3.')

    def test_missing_metadata(self):
        self.assertEqual(tr('Guardada · sin portada, álbum, año','en'),'Saved · missing cover art, album, year')
        self.assertEqual(tr('Actualizada · sin letra','pt-BR'),'Atualizada · sem letra')
        self.assertEqual(tr('Guardada · sin Otra cosa','en'),'Guardada · sin Otra cosa')

    def test_network(self):
        self.assertEqual(tr('El servicio respondió con HTTP 429. Revisa el acceso o inténtalo más tarde.','en'),
                         'The service returned HTTP 429. Check access or try again later.')
        self.assertEqual(tr('No se pudo resolver el DNS de open.spotify.com.','pt-BR'),
                         'Não foi possível resolver o DNS de open.spotify.com.')
        self.assertEqual(tr('Tiempo de espera agotado al consultar open.spotify.com.','en'),
                         'Request to open.spotify.com timed out.')
        self.assertEqual(tr('Error de conexión HTTPS con open.spotify.com: OSError.','en'),
                         'HTTPS connection error with open.spotify.com: OSError.')

    def test_error_context(self):
        self.assertEqual(tr('Error · No hay audio reconocible para etiquetar.','en'),
                         'Error · No recognizable audio to tag.')
        self.assertEqual(tr('Conversión fallida. arbitrary ffmpeg error','pt-BR'),
                         'Falha na conversão. arbitrary ffmpeg error')
        self.assertEqual(tr('No se pudo verificar disco, duración, portada','en'),
                         'Could not verify album, duration, cover art')
        self.assertEqual(tr('Error · unknown exception','pt-BR'),'Erro · unknown exception')
        self.assertEqual(tr('Error · Error · unknown exception','en'),'Error · Error · unknown exception')

    def test_warning_combinations(self):
        text='La ficha puede estar incompleta. Solo se incluyen las pistas visibles. 2 elementos omitidos sin información de canción.'
        self.assertEqual(tr(text,'en'),
                         'The metadata may be incomplete. Only visible tracks are included. 2 items omitted without track metadata.')
        self.assertEqual(tr('El archivo no existe.\nNo se pudo identificar el contenido.','pt-BR'),
                         'O arquivo não existe.\nNão foi possível identificar o conteúdo.')

    def test_release_versions(self):
        self.assertEqual(tr('Versión actual: 0.2.1.6\nNueva versión: 0.2.1.10','en'),
                         'Current version: 0.2.1.6\nNew version: 0.2.1.10')

    def test_all_static_keys(self):
        from idiomas import _MESSAGES
        for key, variants in _MESSAGES.items():
            self.assertEqual(len(variants), 7, key)
            for lang, _ in LANGS:
                self.assertIsInstance(tr(key,lang), str)
                self.assertTrue(tr(key,lang), key)

    def test_all_dynamic(self):
        for lang, _ in LANGS:
            for message in ('COLA   /   2 DE 7', 'Guardar selección (2)',
                            '5 pistas nuevas. El archivo no existe.',
                            '1 de 2 guardadas. 1 con datos pendientes. Pasa el cursor por el estado para ver detalles.',
                            'Descargando · 47 %','Convirtiendo a WAV…','Guardada · sin portada, álbum',
                            'No se pudo verificar disco, duración, portada','Error · unknown exception',
                            'El servicio respondió con HTTP 429. Revisa el acceso o inténtalo más tarde.',
                            'No se pudo resolver el DNS de open.spotify.com.',
                            'Versión actual: 0.2.1.6\nNueva versión: 0.2.1.10'):
                translated = tr(message,lang)
                self.assertTrue(translated)
                if lang != 'es' and not (lang == 'en' and message == 'Error · unknown exception'):
                    self.assertNotEqual(translated, message, (lang,message))
        self.assertEqual(tr('⚙  Ajustes','fr'),'⚙  Paramètres')
        self.assertEqual(tr('⚙  Ajustes','ru'),'⚙  Настройки')
        self.assertEqual(tr('Guardar selección','zh-CN'),'保存所选')
        self.assertEqual(tr('Guardar selección','zh-TW'),'儲存所選')
        self.assertEqual(tr('Buscar actualizaciones','ja'),'更新を確認')

if __name__ == '__main__':
    unittest.main()
