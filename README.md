# reelpull

**Download Instagram Reels, TikTok videos and YouTube Shorts from your terminal — one command, no account, no watermark.**

[![PyPI version](https://img.shields.io/pypi/v/reelpull.svg)](https://pypi.org/project/reelpull/)
[![PyPI downloads](https://img.shields.io/pypi/dm/reelpull.svg)](https://pypi.org/project/reelpull/)
[![Python versions](https://img.shields.io/pypi/pyversions/reelpull.svg)](https://pypi.org/project/reelpull/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

![reelpull demo](https://raw.githubusercontent.com/reelpull/reelpull/main/media/demo.gif)

`reelpull` is a tiny command-line video downloader for the three places short videos actually live: **Instagram Reels**, **TikTok**, and **YouTube Shorts**. Paste a link — or ten — and get the MP4 on disk with a clean filename. No browser extensions, no sketchy ad-filled downloader sites, no login required for public posts.

It is a thin, friendly CLI on top of [yt-dlp](https://github.com/yt-dlp/yt-dlp), so it inherits yt-dlp's platform coverage and stays working when the sites change.

## Why reelpull

- **One command.** `reelpull <link>` and you're done.
- **Batch-friendly.** Pass several links, a text file, or pipe your clipboard straight in.
- **No account.** Public Reels, TikToks and Shorts download without logging in.
- **Clean output.** Files are saved as `Title [id].mp4` — no `video_final_v2(1).mp4` garbage.
- **Metadata first.** `--info` shows title, author, duration, resolution and size before you commit bandwidth.
- **Audio-only mode.** `--audio` grabs just the sound track (mp3/m4a).
- **Readable progress.** A real progress bar with speed and ETA.

## Install

```bash
pip install reelpull
```

Or run it without installing:

```bash
pipx install reelpull
```

Requires Python 3.9+.

## Windows .exe

No Python? Grab `reelpull.exe` from the [Releases](https://github.com/reelpull/reelpull/releases) page and run it from `cmd` or PowerShell:

```powershell
.\reelpull.exe --help
```

The executable is built by the `build-exe` workflow on every release (PyInstaller, single file).

## Quick start

```bash
# Instagram Reel
reelpull https://www.instagram.com/reel/DhfE8dGMz1w/

# TikTok (short links work too)
reelpull https://vm.tiktok.com/ZMabc123/

# YouTube Short
reelpull https://www.youtube.com/shorts/abc123

# Save somewhere specific
reelpull https://www.tiktok.com/@scout2015/video/6718335390845095173 -o ~/Videos

# Several links at once
reelpull URL1 URL2 URL3 -o ~/Videos

# Read links from a file
reelpull --from-file links.txt -o ~/Videos

# Pipe your clipboard (macOS / Linux)
pbpaste | reelpull
xclip -o | reelpull
```

## Usage

```
reelpull [-h] [-o DIR] [--info] [--audio] [--cookies FILE]
         [--from-file FILE] [--quiet] [--version] [URL ...]
```

| Flag | What it does |
| --- | --- |
| `URL ...` | One or more links to Instagram Reels, TikTok videos or YouTube Shorts. Share text containing a link is fine too. |
| `-o, --output DIR` | Folder to save into. Default: current directory. |
| `--info` | Print title, author, duration, resolution and size — download nothing. |
| `--audio` | Save only the audio track (`.mp3` / `.m4a`). |
| `--cookies FILE` | Netscape cookie file, for private or age-gated posts. |
| `--from-file FILE` | Read URLs from a text file, one per line. |
| `--quiet` | Print only errors and saved file paths (script-friendly). |
| `--version` | Print the version and exit. |

### Examples

```bash
$ reelpull --info https://www.tiktok.com/@scout2015/video/6718335390845095173
Scramble up ur name & I’ll try to guess it😍❤️ #foryoupage #petsoftikt...
  platform: TikTok
  author:   scout2015
  duration: 0:10
  resolution: 720x1280
  size:     1.5 MB
  url:      https://www.tiktok.com/@scout2015/video/6718335390845095173
```

```bash
$ reelpull https://www.instagram.com/reel/DhfE8dGMz1w/ -o ~/Videos
  ████████████████████████ 100%  9.6 MB / 9.6 MB  2.1 MB/s
  ✓ saved /home/you/Videos/Video by karanjohar [DhfE8dGMz1w].mp4  9.6 MB
```

## FAQ

**Is it free?**
Yes — MIT licensed, no signup, no limits built in.

**Do I need an Instagram or TikTok account?**
No. Public Reels, TikToks and Shorts work logged out. For private or age-gated posts, pass `--cookies cookies.txt`.

**Where do the files go?**
Into the current directory by default, or wherever `-o` points.

**Why does it depend on yt-dlp?**
Because yt-dlp is the most reliable extractor for these sites and is maintained daily. reelpull adds the ergonomics: URL detection from share text, stdin piping, clean filenames, `--info`, and a readable progress bar.

**Does it work on Windows / macOS / Linux?**
Yes. It's pure Python and the console script is installed on every platform.

**It failed on a link — what now?**
Update the engine first: `pip install -U yt-dlp`. If it still fails, open an issue with the link.

## Keywords

instagram reels downloader · tiktok downloader · youtube shorts downloader · reel downloader · reels · tiktok · instagram · shorts · video downloader · python cli · command line · mp4 · no watermark

## Development

```bash
git clone https://github.com/reelpull/reelpull
cd reelpull
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

Build and check a release:

```bash
python -m build
twine check dist/*
```

## License

MIT — see [LICENSE](LICENSE).
