"""Command-line interface for reelpull."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Iterable, Optional

from . import __version__
from .core import (
    MediaInfo,
    ReelPullError,
    download,
    extract_urls,
    format_duration,
    human_size,
    probe,
)

DESCRIPTION = "Download Instagram Reels, TikTok videos and YouTube Shorts from the terminal."

EPILOG = """examples:
  reelpull https://www.instagram.com/reel/DhfE8dGMz1w/
  reelpull https://vm.tiktok.com/ZMabc123/ -o ~/Videos
  reelpull --info https://www.tiktok.com/@scout2015/video/6718335390845095173
  reelpull --audio https://www.youtube.com/shorts/abc123
  pbpaste | reelpull            # URLs straight from the clipboard (macOS)
  xclip -o | reelpull           # ...or Linux
"""


class _Style:
    def __init__(self, enabled: bool) -> None:
        self.enabled = enabled

    def _wrap(self, code: str, text: str) -> str:
        return f"\033[{code}m{text}\033[0m" if self.enabled else text

    def bold(self, text: str) -> str:
        return self._wrap("1", text)

    def dim(self, text: str) -> str:
        return self._wrap("2", text)

    def green(self, text: str) -> str:
        return self._wrap("32", text)

    def red(self, text: str) -> str:
        return self._wrap("31", text)

    def cyan(self, text: str) -> str:
        return self._wrap("36", text)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="reelpull",
        description=DESCRIPTION,
        epilog=EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "urls",
        nargs="*",
        metavar="URL",
        help="link(s) to an Instagram Reel, TikTok video or YouTube Short",
    )
    parser.add_argument(
        "-o",
        "--output",
        default=".",
        metavar="DIR",
        help="folder to save into (default: current directory)",
    )
    parser.add_argument(
        "--info",
        action="store_true",
        help="show title, author, duration and size without downloading",
    )
    parser.add_argument(
        "--audio",
        action="store_true",
        help="save only the audio track (mp3/m4a)",
    )
    parser.add_argument(
        "--cookies",
        metavar="FILE",
        help="Netscape cookie file for private or age-gated posts",
    )
    parser.add_argument(
        "--from-file",
        metavar="FILE",
        help="read URLs from a text file, one per line",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="print only errors and the saved file paths",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def _read_stdin_urls() -> list[str]:
    if sys.stdin is None or sys.stdin.isatty():
        return []
    try:
        return extract_urls(sys.stdin.read())
    except Exception:
        return []


def _collect_urls(args: argparse.Namespace) -> list[str]:
    chunks: list[str] = list(args.urls)
    if args.from_file:
        try:
            chunks.append(Path(args.from_file).expanduser().read_text(encoding="utf-8"))
        except OSError as exc:
            print(f"reelpull: cannot read {args.from_file}: {exc}", file=sys.stderr)
    if not chunks:
        chunks.append("\n".join(_read_stdin_urls()))
    return extract_urls("\n".join(chunks))


def _print_info(info: MediaInfo, style: _Style) -> None:
    lines = [
        ("title", info.title),
        ("platform", info.platform),
        ("author", info.uploader or "?"),
        ("duration", format_duration(info.duration)),
        ("resolution", info.resolution),
        ("size", human_size(info.filesize)),
        ("url", info.url),
    ]
    print(style.bold(info.title))
    for key, value in lines[1:]:
        print(f"  {style.dim(key + ':'):<16} {value}")


def _encodes(ch: str) -> bool:
    """True when the current stdout encoding can represent *ch*."""
    enc = getattr(sys.stdout, "encoding", None) or "utf-8"
    try:
        ch.encode(enc)
        return True
    except (UnicodeEncodeError, LookupError):
        return False


def _make_progress(style: _Style):
    state = {"last": -1}
    full, empty = ("█", "·") if _encodes("█") else ("#", "-")

    def hook(data: dict) -> None:
        if data.get("status") == "downloading":
            total = data.get("total_bytes") or data.get("total_bytes_estimate") or 0
            done = data.get("downloaded_bytes") or 0
            pct = int(done * 100 / total) if total else 0
            if pct == state["last"]:
                return
            state["last"] = pct
            speed = data.get("speed") or 0
            bar_len = 24
            filled = int(bar_len * pct / 100)
            bar = full * filled + empty * (bar_len - filled)
            line = (
                f"  {style.cyan(bar)} {pct:3d}%  "
                f"{human_size(done)} / {human_size(total or None)}  "
                f"{human_size(speed)}/s"
            )
            sys.stdout.write("\r" + line + " " * 4)
            sys.stdout.flush()
            if pct >= 100:
                sys.stdout.write("\r" + " " * 80 + "\r")
                sys.stdout.flush()

    return hook


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    style = _Style(enabled=sys.stdout.isatty())

    urls = _collect_urls(args)
    if not urls:
        parser.print_help()
        return 2

    failures = 0
    for index, url in enumerate(urls, start=1):
        prefix = f"[{index}/{len(urls)}] " if len(urls) > 1 else ""
        if not args.quiet:
            print(f"{style.dim(prefix)}{style.bold(url)}")
        try:
            if args.info:
                _print_info(probe(url, cookiefile=args.cookies), style)
                continue
            hook = None if (args.quiet or not sys.stdout.isatty()) else _make_progress(style)
            paths = download(
                url,
                args.output,
                audio_only=args.audio,
                cookiefile=args.cookies,
                on_progress=hook,
            )
            for path in paths:
                try:
                    size = human_size(path.stat().st_size)
                except OSError:
                    size = "?"
                if args.quiet:
                    print(path)
                else:
                    mark = "✓" if _encodes("✓") else "+"
                    print(f"  {style.green(mark)} saved {style.bold(str(path))}  {style.dim(size)}")
        except ReelPullError as exc:
            failures += 1
            mark = "✗" if _encodes("✗") else "x"
            print(f"  {style.red(mark)} {exc}", file=sys.stderr)
        except KeyboardInterrupt:  # pragma: no cover
            print("\nreelpull: interrupted", file=sys.stderr)
            return 130
    return 1 if failures else 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
