import streamlit as st

from clipscout import config
from clipscout.models import Moment
from clipscout.sources import SourceError, parse_source, youtube
from clipscout.ui.components import moment_card
from clipscout.ui.styles import CSS

st.set_page_config(page_title=config.APP_NAME, page_icon="🎬", layout="centered")
st.markdown(CSS, unsafe_allow_html=True)

ss = st.session_state
ss.setdefault("video", None)
ss.setdefault("demo", False)


def reset():
    ss.video = None
    ss.demo = False
    ss.url_input = ""


st.markdown("<p class='cs-brand'>ClipScout <span>AI</span></p>", unsafe_allow_html=True)
st.markdown(f"<p class='cs-tag'>{config.TAGLINE}</p>", unsafe_allow_html=True)

url = st.text_input("YouTube URL", key="url_input",
                    placeholder="https://www.youtube.com/watch?v=...",
                    label_visibility="collapsed")
c1, c2 = st.columns([3, 1])
analyze = c1.button("Analyze Video", type="primary", use_container_width=True)
c2.button("Reset", on_click=reset, use_container_width=True)

if analyze:
    try:
        ss.video = parse_source(url)
        ss.demo = False
    except SourceError as e:
        ss.video = None
        st.error(str(e))

video = ss.video
if video:
    st.divider()
    left, right = st.columns([1, 2])
    left.image(youtube.thumbnail_url(video.video_id))
    right.markdown(f"**Source:** YouTube  \n**Video ID:** `{video.video_id}`")
    right.caption("Title and channel arrive in Milestone 2.")

    st.markdown("##### Progress")
    st.progress(0.0, text="Fetching captions: coming in Milestone 2")
    st.info("Analysis isn't wired up yet. The layout below uses clearly labeled sample data.")
    if st.button("Preview results layout"):
        ss.demo = True

if ss.demo and video:
    st.markdown("##### Results (sample data)")
    sample = Moment(
        rank=1, title="Sample moment", start=754, end=801,
        excerpt="This is placeholder text, not from the real video.",
        hook="Sample hook goes here", caption="Sample caption goes here",
        reason="Sample reason", score=82, analysis_mode="sample",
    )
    moment_card(sample, video.video_id)
    st.caption("Scores are AI estimates, not predictions of viral performance.")
