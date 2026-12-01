import codecs
import logging
import zipfile
from pathlib import Path
from typing import Literal

import puremagic

log = logging.getLogger(__name__)

Kind = Literal["text", "image", "audio", "pdf", "docx"]


class UnsupportedFileType(ValueError):
  """Dateityp wird von der Pipeline nicht verarbeitet."""


def _sniff_mime(path: Path) -> str | None:
  try:
    matches = puremagic.magic_file(str(path))
  except (puremagic.PureError, ValueError, OSError):
    return None
  for match in matches:
    if match.mime_type:
      return match.mime_type.lower()
  return None


def _kind_from_zip(path: Path) -> Kind | None:
  if not zipfile.is_zipfile(path):
    return None
  try:
    with zipfile.ZipFile(path) as archive:
      names = set(archive.namelist())
  except (zipfile.BadZipFile, OSError):
    return None

  if "word/document.xml" in names:
    return "docx"
  return None


def _looks_like_text(path: Path, sample: int = 8192) -> bool:
  with open(path, "rb") as f:
    data = f.read(sample)
  if not data or b"\x00" in data:
    return False
  try:
    decoder = codecs.getincrementaldecoder("utf-8")()
    decoder.decode(data, final=False)
  except UnicodeDecodeError:
    return False
  return True


def detect_type(path: Path | str) -> Kind:
  path = Path(path)
  if not path.is_file():
    raise FileNotFoundError(path)

  mime = _sniff_mime(path)

  # ZIP-Formate wie DOCX vor generischen MIME-Treffern prüfen
  if zip_kind := _kind_from_zip(path):
    return zip_kind

  if mime:
    if mime.startswith("image/"):
      return "image"
    if mime.startswith("audio/"):
      return "audio"
    if mime == "application/pdf":
      return "pdf"
    if mime.startswith("text/"):
      return "text"

  if _looks_like_text(path):
    return "text"

  log.warning("Nicht unterstützter Dateityp: %s (mime=%s)", path.name, mime)
  raise UnsupportedFileType(f"{path.name} (mime={mime})")