import streamlit as st

from clipscout.models import Moment
from clipscout.sources import youtube


def fmt_time(s: float) -> str:
    s = int(s)
    h, r = divmod(s, 3600)
    m, sec = divmod(r, 60)
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"


def moment_card(m: Moment, video_id: str):
    with st.container(border=True):
        top = st.columns([5, 1])
        top[0].markdown(f"**#{m.rank}  {m.title}**")
        top[1].markdown(f"<span class='cs-score'>{m.score}/100</span>", unsafe_allow_html=True)
        st.markdown(
            f"<span class='cs-pill'>{fmt_time(m.start)} to {fmt_time(m.end)}</span>"
            f"<span class='cs-pill'>{int(m.duration)}s</span>"
            f"<span class='cs-pill'>{m.analysis_mode}</span>",
            unsafe_allow_html=True,
        )
        st.caption(f"Why: {m.reason}")
        st.markdown(f"> {m.excerpt}")
        st.markdown("**Hook**")
        st.code(m.hook, language=None)
        st.markdown("**Caption**")
        st.code(m.caption, language=None)
        st.markdown("**Timestamp**")
        st.code(f"{fmt_time(m.start)} - {fmt_time(m.end)}", language=None)
        st.link_button("Open at timestamp", youtube.timestamp_url(video_id, m.start))
