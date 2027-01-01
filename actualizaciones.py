"""Consulta voluntaria de actualizaciones; no descarga ni ejecuta programas."""
from dataclasses import dataclass
from html.parser import HTMLParser
import json
import re
import unicodedata
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

VERSION = "0.2.1.6"
API_URL = "https://api.github.com/repos/fael001/SpoMusic/releases/latest"
RELEASE_ROOT = "https://github.com/fael001/SpoMusic/releases/tag/"
TIMEOUT = 8
MAX_RESPONSE = 262_144
MAX_NOTAS = 4000
_TAG = re.compile(r"v((?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){3})", re.ASCII)


@dataclass(frozen=True)
class Release:
    version: str
    notas: str
    url: str


class UpdateError(RuntimeError):
    """Consulta no completada o respuesta no valida (sin detalles remotos)."""


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # El endpoint es fijo; tampoco seguir otros endpoints del mismo dominio.
        raise UpdateError("unexpected_redirect")


class _PlainNotes(HTMLParser):
    """Extrae texto, nunca interpreta atributos, enlaces ni contenido activo."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.hidden = []

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "iframe", "object", "template"):
            self.hidden.append(tag)
        elif not self.hidden and tag in ("br", "p", "div", "li", "hr", "h1", "h2", "h3", "h4"):
            self.parts.append("\n")

    def handle_startendtag(self, tag, attrs):
        if not self.hidden and tag in ("br", "hr"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if self.hidden and self.hidden[-1] == tag:
            self.hidden.pop()
        elif not self.hidden and tag in ("p", "div", "li", "h1", "h2", "h3", "h4"):
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)


def sanear_notas(value):
    """Texto remoto para mostrar EXCLUSIVAMENTE con setPlainText/PlainText."""
    if not isinstance(value, str):
        return ""
    parser = _PlainNotes()
    parser.feed(value.replace("\r\n", "\n").replace("\r", "\n"))
    parser.close()
    value = "".join(parser.parts)
    value = "".join(
        ch if ch in "\n\t" or not unicodedata.category(ch).startswith("C") else ""
        for ch in value
    ).replace("\t", " ")
    value = re.sub(r"\n{3,}", "\n\n", value).strip()
    if len(value) > MAX_NOTAS:
        value = value[:MAX_NOTAS - 1] + "\u2026"
    return value


def _version_tuple(version):
    return tuple(int(part) for part in version.split("."))


def _parse(payload):
    if not isinstance(payload, dict):
        raise UpdateError("invalid_response")
    if payload.get("draft") is not False or payload.get("prerelease") is not False:
        raise UpdateError("not_stable")
    tag = payload.get("tag_name")
    match = _TAG.fullmatch(tag) if isinstance(tag, str) else None
    if match is None:
        raise UpdateError("invalid_version")
    version = match.group(1)
    # No se confia en un destino entregado por la red: se construye localmente,
    # y se exige que GitHub confirme exactamente esa ruta.
    url = RELEASE_ROOT + tag
    if payload.get("html_url") != url:
        raise UpdateError("invalid_release_url")
    if _version_tuple(version) <= _version_tuple(VERSION):
        return None
    return Release(version, sanear_notas(payload.get("body")), url)


def consultar():
    """Devuelve Release para una version estable mayor, None si no hay, o UpdateError.

    Sin telemetria: solo una solicitud GET al endpoint publico, sin cuenta,
    credenciales, identificador de equipo ni parametros. No se sigue redireccion.
    Ejecutar en un worker para no bloquear el hilo de interfaz.
    """
    request = Request(
        API_URL,
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "SpoMusic-UpdateCheck",
        },
        method="GET",
    )
    try:
        with build_opener(_NoRedirect()).open(request, timeout=TIMEOUT) as response:
            if response.geturl() != API_URL or response.getcode() != 200:
                raise UpdateError("unexpected_response")
            raw = response.read(MAX_RESPONSE + 1)
            if len(raw) > MAX_RESPONSE:
                raise UpdateError("response_too_large")
        return _parse(json.loads(raw.decode("utf-8")))
    except UpdateError:
        raise
    except (URLError, OSError, ValueError, RecursionError) as exc:
        raise UpdateError("unavailable") from exc