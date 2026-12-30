<div align="center">

# reelpull

**Download Instagram Reels, TikTok videos and YouTube Shorts from your terminal — one command, no account, no watermark.**

[![PyPI](https://img.shields.io/pypi/v/reelpull?color=blue&logo=pypi&logoColor=white)](https://pypi.org/project/reelpull/)
[![Release](https://img.shields.io/github/v/release/apc9nine/reelpull?color=blue&logo=github)](https://github.com/apc9nine/reelpull/releases)
[![Downloads](https://img.shields.io/github/downloads/apc9nine/reelpull/total?color=2ea44f&logo=github)](https://github.com/apc9nine/reelpull/releases)
[![Tests](https://img.shields.io/github/actions/workflow/status/apc9nine/reelpull/tests.yml?branch=main&label=tests)](https://github.com/apc9nine/reelpull/actions)
[![Python](https://img.shields.io/badge/python-3.9%2B-3776ab?logo=python&logoColor=white)](pyproject.toml)
[![License](https://img.shields.io/badge/license-MIT-2ea44f)](LICENSE)
[![Stars](https://img.shields.io/github/stars/apc9nine/reelpull?style=social)](https://github.com/apc9nine/reelpull/stargazers)

[**⬇ Download reelpull.exe**](https://github.com/apc9nine/reelpull/releases/latest/download/reelpull.exe) · [Quick start](#quick-start) · [Usage](#usage) · [FAQ](#faq)

</div>

![reelpull demo](https://raw.githubusercontent.com/apc9nine/reelpull/main/media/demo.gif)

`reelpull` is a tiny command-line video downloader for the three places short videos actually live: **Instagram Reels**, **TikTok**, and **YouTube Shorts**. Paste a link — or ten — and get the MP4 on disk with a clean filename. No browser extensions, no ad-filled downloader sites, no login needed for public posts.

It is a thin, friendly CLI on top of [yt-dlp](https://github.com/yt-dlp/yt-dlp), so it inherits yt-dlp's platform coverage and keeps working when the sites change.

## Features

| | |
| --- | --- |
| **One command** | `reelpull <link>` and the video is on disk. |
| **Batch-friendly** | Several links, a text file, or your clipboard piped straight in. |
| **No account** | Public Reels, TikToks and Shorts download without logging in. |
| **Clean filenames** | Saved as `Title [id].mp4` — not `video_final_v2(1).mp4`. |
| **Metadata first** | `--info` shows title, author, duration, resolution and size before you download. |
| **Audio only** | `--audio` grabs just the sound track (mp3/m4a). |
| **Real progress bar** | Transfer speed, size and ETA. |
| **Windows exe** | No Python? Grab the single-file `.exe` from Releases. |
| **Cross-platform** | Windows, macOS and Linux — pure Python, no build steps. |

## Install

**Windows (no Python needed):** download [`reelpull.exe`](https://github.com/apc9nine/reelpull/releases/latest/download/reelpull.exe) and run it from `cmd` or PowerShell:

```powershell
.\reelpull.exe --help
```

**Any platform with Python 3.9+:**

```bash
pip install reelpull
```

or without installing:

```bash
pipx install reelpull
```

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

### Example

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

## Supported platforms

| Platform | Links | Notes |
| --- | --- | --- |
| **Instagram** | `/reel/…`, `/reels/…`, `/p/…` | Public posts work without login. Use `--cookies` for private/age-gated. |
| **TikTok** | `tiktok.com/@user/video/…`, `vm.tiktok.com/…` | Short share links are resolved automatically. |
| **YouTube Shorts** | `youtube.com/shorts/…`, `youtu.be/…` | Any YouTube URL works, not just Shorts. |

## FAQ

**Is it free?**
Yes — MIT licensed, no signup, no limits built in.

**Do I need an Instagram or TikTok account?**
No. Public Reels, TikToks and Shorts work logged out. For private or age-gated posts, pass `--cookies cookies.txt`.

**Where do the files go?**
Into the current directory by default, or wherever `-o` points.

**Why does it depend on yt-dlp?**
Because yt-dlp is the most reliable extractor for these sites and is maintained daily. reelpull adds the ergonomics: URL detection from share text, stdin piping, clean filenames, `--info`, and a readable progress bar.

**Why not use yt-dlp directly?**

| | yt-dlp | reelpull |
| --- | --- | --- |
| Install | `pip install yt-dlp` | `pip install reelpull` |
| Share text with a link | paste the URL only | paste the whole text |
| Output name | `%(title)s [%(id)s].%(ext)s` template | `Title [id].mp4` out of the box |
| Metadata preview | `-F` / `-J` | `reelpull --info <link>` |
| Clipboard piping | `xclip -o \| yt-dlp -a -` | `xclip -o \| reelpull` |

**Does it work on Windows / macOS / Linux?**
Yes. It's pure Python and the console script is installed on every platform. On Windows there's also a standalone `.exe`.

**It failed on a link — what now?**
Update the engine first: `pip install -U yt-dlp`. If it still fails, open an issue with the link.

## Keywords

instagram reels downloader · tiktok downloader · youtube shorts downloader · reel downloader · reels · tiktok · instagram · shorts · video downloader · python cli · command line · mp4 · no watermark · yt-dlp

## Contributing

Issues and PRs are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). If reelpull saved you a click, a ⭐ helps other people find it.

## Related

**More from the same toolbox:** [userhunt](https://github.com/apc9nine/userhunt) — find a username across 15+ social sites from the terminal.

## License

MIT — see [LICENSE](LICENSE).
