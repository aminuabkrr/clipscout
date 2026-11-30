"""Source router. Add new platforms (X, etc.) by adding a module and one line here."""
from clipscout.models import VideoInfo
from . import youtube


class SourceError(Exception):
    """Raised with a message that is safe to show the user."""


def parse_source(url: str) -> VideoInfo:
    url = (url or "").strip()
    if not url:
        raise SourceError("Paste a video link first.")
    info = youtube.parse(url)
    if info is None:
        raise SourceError(
            "That link isn't supported yet. For now ClipScout handles YouTube links."
        )
    return info
