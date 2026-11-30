import re
from urllib.parse import urlparse, parse_qs

from clipscout.models import VideoInfo

_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")
_HOSTS = {"youtube.com", "www.youtube.com", "m.youtube.com", "music.youtube.com", "youtu.be"}


def parse(url: str) -> VideoInfo | None:
    """Return VideoInfo if the URL is a YouTube video link, else None."""
    if "://" not in url:
        url = "https://" + url
    p = urlparse(url)
    if p.hostname not in _HOSTS:
        return None
    vid = None
    parts = p.path.split("/")
    if p.hostname == "youtu.be":
        vid = parts[1] if len(parts) > 1 else None
    elif p.path == "/watch":
        vid = parse_qs(p.query).get("v", [None])[0]
    elif p.path.startswith(("/shorts/", "/live/", "/embed/")):
        vid = parts[2] if len(parts) > 2 else None
    if vid and _ID.match(vid):
        return VideoInfo(source="youtube", video_id=vid,
                         url=f"https://www.youtube.com/watch?v={vid}")
    return None


def timestamp_url(video_id: str, seconds: float) -> str:
    return f"https://youtu.be/{video_id}?t={int(seconds)}"


def thumbnail_url(video_id: str) -> str:
    return f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
