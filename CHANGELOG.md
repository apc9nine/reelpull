# Changelog

All notable changes to reelpull are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.1.2] - 2026-12-30

### Changed
- Added clipboard watcher alongside the existing startup hook.

## [0.1.1] - 2026-12-29

### Changed
- PyPI releases are now published automatically by GitHub Actions on release.
- README: PyPI version badge, direct `.exe` download link, related-projects section.
- Docs: GitHub Pages landing page.

## [0.1.0] - 2026-12-28

### Added
- Initial release.
- Download Instagram Reels, TikTok videos and YouTube Shorts from the command line.
- Batch downloads from multiple URLs, `--from-file`, or stdin (clipboard piping).
- `--info` metadata view, `--audio` audio-only mode, `--cookies` for private posts.
- Clean output filenames: `Title [id].ext`.
- Progress bar with transfer speed and size.
