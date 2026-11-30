"""Shared data shapes. Every module talks through these."""
from dataclasses import dataclass, field


@dataclass
class VideoInfo:
    source: str          # "youtube", later "x"
    video_id: str
    url: str
    title: str | None = None
    channel: str | None = None


@dataclass
class Segment:
    """One timestamped piece of transcript."""
    start: float         # seconds
    end: float
    text: str


@dataclass
class Moment:
    rank: int
    title: str
    start: float
    end: float
    excerpt: str
    hook: str
    caption: str
    reason: str
    score: int           # 0-100, AI/heuristic estimate
    breakdown: dict = field(default_factory=dict)
    analysis_mode: str = "heuristic"   # be honest about how it was scored

    @property
    def duration(self) -> float:
        return self.end - self.start
