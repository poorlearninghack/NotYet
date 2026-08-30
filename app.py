import streamlit as st
from pathlib import Path


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Not Yet.",
    page_icon="↗",
    layout="centered",
    initial_sidebar_state="collapsed",
)


# =========================================================
# LOAD CUSTOM CSS
# =========================================================

CSS_PATH = Path(__file__).parent / "assets" / "style.css"

if CSS_PATH.exists():
    st.markdown(
        f"<style>{CSS_PATH.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )


# =========================================================
# HEADER
# =========================================================

st.html("""
<div class="topbar">

    <div class="brand">
        <span class="brand-mark">↗</span>
        <span>NOT YET.</span>
    </div>

    <div class="topbar-note">
        a small reminder
    </div>

</div>
""")


# =========================================================
# HERO SECTION
# =========================================================

st.html("""
<section class="hero">

    <div class="eyebrow">
        FOR THE PERSON WHO THINKS THEY CAN'T AFFORD TO BEGIN
    </div>

    <h1>
        Your current life<br>
        is <span>not</span> your<br>
        career ceiling.
    </h1>

    <p class="hero-copy">
        Maybe your salary is already committed.
        Maybe your family needs you.
        Maybe you don't have the time, money or energy
        that other people seem to have.
    </p>

    <p class="hero-copy strong">
        That can make the path harder.<br>
        It doesn't make the destination impossible.
    </p>

    <div class="hero-divider"></div>

    <p class="small-line">
        You don't need to have escaped yet.<br>
        You just need to keep building the person who can.
    </p>

</section>
""")


# =========================================================
# REFLECTION QUESTION
# =========================================================

st.html("""
<div class="question-block">

    <div class="question-label">
        IF YOU COULD CHANGE ONE THING...
    </div>

    <div class="question">
        What would earning more<br>
        give you?
    </div>

</div>
""")


# =========================================================
# USER CHOICES
# =========================================================

choices = [
    "More freedom",
    "Less financial pressure",
    "The ability to travel",
    "A better life for my family",
    "More choices",
]

selected = st.radio(
    "Choose one",
    choices,
    label_visibility="collapsed",
)


# =========================================================
# REFLECTION RESPONSE
# =========================================================

if selected:

    st.html(f"""
    <div class="reflection">

        <span class="reflection-label">
            YOU CHOSE
        </span>

        <span class="reflection-value">
            {selected}
        </span>

    </div>

    <div class="reflection-message">

        Then maybe earning more isn't about
        <em>having more.</em>

        <br><br>

        Maybe it's about having
        <strong>more choices.</strong>

    </div>
    """)


# =========================================================
# CLOSING MESSAGE
# =========================================================

st.html("""
<section class="closing">

    <div class="closing-line">
        Build the skill.<br>
        Increase the options.
    </div>

    <div class="closing-subtext">
        You are allowed to want more.
    </div>

    <div class="footer-rule"></div>

    <div class="footer">
        made for anyone building a future
        from a difficult present.
    </div>

</section>
""")