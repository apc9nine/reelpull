"""Unit tests for reelpull (no network required)."""

import pytest

from reelpull import __version__
from reelpull.cli import build_parser, main
from reelpull.core import (
    clean_url,
    extract_urls,
    format_duration,
    human_size,
    is_supported,
    platform_of,
    safe_name,
)


def test_version_is_string():
    assert isinstance(__version__, str) and __version__


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("https://www.instagram.com/reel/DhfE8dGMz1w/", "https://www.instagram.com/reel/DhfE8dGMz1w/"),
        ("  https://vm.tiktok.com/ZMabc123/  ", "https://vm.tiktok.com/ZMabc123/"),
        ("(https://www.youtube.com/shorts/abc123).", "https://www.youtube.com/shorts/abc123"),
        ('"https://www.tiktok.com/@a/video/1"', "https://www.tiktok.com/@a/video/1"),
    ],
)
def test_clean_url(raw, expected):
    assert clean_url(raw) == expected


def test_extract_urls_from_share_text():
    text = (
        "Check this out! https://www.instagram.com/reel/DhfE8dGMz1w/ "
        "and also https://vm.tiktok.com/ZMabc123/, lol. "
        "Duplicate: https://vm.tiktok.com/ZMabc123/"
    )
    assert extract_urls(text) == [
        "https://www.instagram.com/reel/DhfE8dGMz1w/",
        "https://vm.tiktok.com/ZMabc123/",
    ]


def test_extract_urls_empty():
    assert extract_urls("") == []
    assert extract_urls(None) == []


@pytest.mark.parametrize(
    "url, platform",
    [
        ("https://www.tiktok.com/@a/video/1", "TikTok"),
        ("https://vm.tiktok.com/ZMabc123/", "TikTok"),
        ("https://www.instagram.com/reel/abc/", "Instagram"),
        ("https://instagr.am/p/abc/", "Instagram"),
        ("https://www.youtube.com/shorts/abc", "YouTube"),
        ("https://youtu.be/abc", "YouTube"),
        ("https://example.com/video.mp4", "Other"),
        ("not a url", "Other"),
    ],
)
def test_platform_of(url, platform):
    assert platform_of(url) == platform


def test_is_supported():
    assert is_supported("https://www.tiktok.com/@a/video/1")
    assert not is_supported("https://example.com/x")


@pytest.mark.parametrize(
    "name, expected",
    [
        ("hello world", "hello world"),
        ("a/b\\c:d*e?f\"g<h>i|j", "a b c d e f g h i j"),
        ("  ..dots..  ", "dots"),
        ("", "video"),
        ("x" * 200, "x" * 80),
    ],
)
def test_safe_name(name, expected):
    assert safe_name(name) == expected


@pytest.mark.parametrize(
    "seconds, expected",
    [(None, "?"), (0, "0:00"), (5, "0:05"), (95, "1:35"), (3600, "1:00:00"), (3725, "1:02:05")],
)
def test_format_duration(seconds, expected):
    assert format_duration(seconds) == expected


@pytest.mark.parametrize(
    "n, expected",
    [(None, "?"), (0, "?"), (512, "512 B"), (1536, "1.5 KB"), (5 * 1024 * 1024, "5.0 MB")],
)
def test_human_size(n, expected):
    assert human_size(n) == expected


def test_parser_defaults():
    args = build_parser().parse_args(["https://vm.tiktok.com/ZMabc123/"])
    assert args.urls == ["https://vm.tiktok.com/ZMabc123/"]
    assert args.output == "."
    assert args.info is False
    assert args.audio is False


def test_main_version(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert "reelpull" in capsys.readouterr().out


def test_main_no_urls_prints_help(capsys):
    code = main([])
    assert code == 2
    assert "usage:" in capsys.readouterr().out
