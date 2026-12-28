"""Core helpers for reelpull: URL handling, metadata probing and downloading."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable, Optional
from urllib.parse import urlparse

__all__ = [
    "ReelPullError",
    "MediaInfo",
    "clean_url",
    "extract_urls",
    "platform_of",
    "is_supported",
    "safe_name",
    "format_duration",
    "human_size",
    "probe",
    "download",
]

URL_RE = re.compile(r"https?://[^\s<>\"')\]]+")

_PLATFORMS = (
    ("tiktok.com", "TikTok"),
    ("instagram.com", "Instagram"),
    ("instagr.am", "Instagram"),
    ("youtube.com", "YouTube"),
    ("youtu.be", "YouTube"),
)

_DEFAULT_TEMPLATE = "%(title).80s [%(id)s].%(ext)s"


class ReelPullError(RuntimeError):
    """Raised when a link cannot be probed or downloaded."""


# ──────────────────────────────────────────────────────────────────────────
#  URL helpers
# ──────────────────────────────────────────────────────────────────────────


def clean_url(url: str) -> str:
    """Strip whitespace, wrapping punctuation and trailing sentence marks."""
    url = (url or "").strip().lstrip("<([{\"'`").rstrip("<>\"'`")
    while url and url[-1] in ".,;:!?)]}":
        url = url[:-1]
    return url


def extract_urls(text: str) -> list[str]:
    """Pull every unique http(s) URL out of arbitrary text (e.g. a share blurb)."""
    seen: set[str] = set()
    out: list[str] = []
    for match in URL_RE.finditer(text or ""):
        url = clean_url(match.group(0))
        if url and url not in seen:
            seen.add(url)
            out.append(url)
    return out


def platform_of(url: str) -> str:
    """Return ``TikTok`` / ``Instagram`` / ``YouTube`` / ``Other`` for a URL."""
    host = (urlparse(clean_url(url)).hostname or "").lower()
    for suffix, name in _PLATFORMS:
        if host == suffix or host.endswith("." + suffix):
            return name
    return "Other"


def is_supported(url: str) -> bool:
    """True when the link points at one of the three supported platforms."""
    return platform_of(url) != "Other"


# ──────────────────────────────────────────────────────────────────────────
#  Formatting helpers
# ──────────────────────────────────────────────────────────────────────────


def safe_name(name: str, maxlen: int = 80) -> str:
    """Make a string safe for use as a filename on every major OS."""
    name = re.sub(r"[\\/:*?\"<>|\x00-\x1f]", " ", name or "")
    name = re.sub(r"\s+", " ", name).strip(" .")
    if len(name) > maxlen:
        name = name[:maxlen].rstrip(" .")
    return name or "video"


def format_duration(seconds: Optional[float]) -> str:
    """``95`` -> ``1:35``; ``None`` -> ``?``."""
    if seconds is None:
        return "?"
    seconds = int(round(seconds))
    hours, rem = divmod(seconds, 3600)
    minutes, secs = divmod(rem, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def human_size(num_bytes: Optional[float]) -> str:
    """``1536000`` -> ``1.5 MB``; ``None`` -> ``?``."""
    if not num_bytes or num_bytes < 0:
        return "?"
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024.0
    return f"{size:.1f} TB"


# ──────────────────────────────────────────────────────────────────────────
#  Metadata + download
# ──────────────────────────────────────────────────────────────────────────


@dataclass
class MediaInfo:
    url: str
    platform: str
    title: str
    uploader: str = ""
    duration: Optional[float] = None
    width: Optional[int] = None
    height: Optional[int] = None
    ext: str = "mp4"
    thumbnail: str = ""
    filesize: Optional[int] = None

    @property
    def resolution(self) -> str:
        if self.width and self.height:
            return f"{self.width}x{self.height}"
        return "?"


def _yt_dlp():
    try:
        import yt_dlp  # type: ignore
    except ImportError as exc:  # pragma: no cover - dependency is declared
        raise ReelPullError(
            "yt-dlp is not installed. Run: pip install yt-dlp"
        ) from exc
    return yt_dlp


def _first_entry(info: dict) -> dict:
    """Unwrap playlists / carousels down to the first real media entry."""
    seen = 0
    while isinstance(info, dict) and info.get("entries") is not None and seen < 5:
        entries = [e for e in info["entries"] if e]
        if not entries:
            raise ReelPullError("the link contains no downloadable media")
        info = entries[0]
        seen += 1
    return info


def probe(url: str, cookiefile: Optional[str] = None) -> MediaInfo:
    """Fetch metadata for *url* without downloading anything."""
    yt_dlp = _yt_dlp()
    opts = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "skip_download": True,
        "socket_timeout": 30,
    }
    if cookiefile:
        opts["cookiefile"] = cookiefile
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            raw = ydl.extract_info(url, download=False)
    except Exception as exc:  # yt-dlp raises many error types
        raise ReelPullError(f"could not read {url}: {exc}") from exc
    raw = _first_entry(raw)
    if not raw:
        raise ReelPullError(f"no media found at {url}")
    return MediaInfo(
        url=raw.get("webpage_url") or url,
        platform=platform_of(url),
        title=(raw.get("title") or "video").strip(),
        uploader=(raw.get("uploader") or raw.get("channel") or "").strip(),
        duration=raw.get("duration"),
        width=raw.get("width"),
        height=raw.get("height"),
        ext=raw.get("ext") or "mp4",
        thumbnail=raw.get("thumbnail") or "",
        filesize=raw.get("filesize") or raw.get("filesize_approx"),
    )


def download(
    url: str,
    outdir: str | Path = ".",
    *,
    audio_only: bool = False,
    cookiefile: Optional[str] = None,
    on_progress: Optional[Callable[[dict], None]] = None,
    template: str = _DEFAULT_TEMPLATE,
) -> list[Path]:
    """Download the media at *url* into *outdir* and return the written paths."""
    yt_dlp = _yt_dlp()
    outdir = Path(outdir).expanduser()
    outdir.mkdir(parents=True, exist_ok=True)

    opts = {
        "outtmpl": {"default": str(outdir / template)},
        "format": "bestaudio/best" if audio_only else "best[ext=mp4]/best",
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "windowsfilenames": True,
        "retries": 3,
        "socket_timeout": 30,
        "overwrites": False,
    }
    if cookiefile:
        opts["cookiefile"] = cookiefile
    if on_progress is not None:
        opts["progress_hooks"] = [on_progress]
    if audio_only:
        opts["outtmpl"] = {"default": str(outdir / "%(title).80s [%(id)s].%(ext)s")}

    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            raw = ydl.extract_info(url, download=True)
    except Exception as exc:
        raise ReelPullError(f"download failed for {url}: {exc}") from exc

    raw = _first_entry(raw)
    paths: list[Path] = []
    for item in raw.get("requested_downloads") or []:
        fp = item.get("filepath")
        if fp:
            paths.append(Path(fp))
    if not paths:
        fp = raw.get("filepath")
        if fp:
            paths.append(Path(fp))
    if not paths:
        raise ReelPullError(f"download finished but no file was written for {url}")
    return paths
