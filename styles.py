
import streamlit as st

def apply_theme(theme):
    dark = theme == "Dark"

    bg = "#0b1220" if dark else "#f5f7fb"
    surface = "#121d30" if dark else "#ffffff"
    text = "#edf3ff" if dark else "#17233b"
    muted = "#a9b7cc" if dark else "#64748b"
    border = "#263650" if dark else "#e4eaf2"
    accent = "#69a7ff" if dark else "#2457d6"

    st.markdown(f"""
    <style>
    .stApp {{
        background: {bg};
        color: {text};
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    .block-container {{
        max-width: 1180px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }}

    h1, h2, h3, p, label, span, div {{
        color: inherit;
    }}

    .brand {{
        font-size: 1.65rem;
        font-weight: 850;
        letter-spacing: -.04em;
        color: {text};
    }}

    .tagline {{
        font-size: .82rem;
        color: {muted};
        margin-top: -3px;
    }}

    .hero {{
        background: {surface};
        border: 1px solid {border};
        border-radius: 26px;
        padding: 4rem 3.2rem;
        margin: 1.2rem 0 2.5rem;
        box-shadow: 0 18px 55px rgba(20,40,80,.07);
    }}

    .hero h1 {{
        font-size: clamp(2.5rem,5vw,4.4rem);
        line-height: 1.08;
        letter-spacing: -.055em;
        margin: .8rem 0 1rem;
        color: {text};
    }}

    .hero h1 span {{
        color: {accent} !important;
    }}

    .hero p {{
        max-width: 650px;
        font-size: 1.08rem;
        line-height: 1.7;
        color: {muted};
    }}

    .eyebrow {{
        font-size: .75rem;
        font-weight: 800;
        letter-spacing: .16em;
        color: {accent};
    }}

    .feature {{
        height: 190px;
        background: {surface};
        border: 1px solid {border};
        border-radius: 18px;
        padding: 1.2rem;
        box-shadow: 0 8px 24px rgba(20,40,80,.04);
    }}

    .feature-icon {{
        font-size: 1.6rem;
    }}

    .feature h3 {{
        font-size: 1.05rem;
        margin: .6rem 0 .35rem;
        color: {text};
    }}

    .feature p {{
        font-size: .88rem;
        line-height: 1.5;
        color: {muted};
    }}

    .steps {{
        margin-top: 2rem;
        padding: 1.8rem;
        background: {surface};
        border: 1px solid {border};
        border-radius: 20px;
    }}

    .step-row {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 1rem;
        flex-wrap: wrap;
        color: {accent};
        font-weight: 700;
        padding-top: 1rem;
    }}

    .footer {{
        text-align: center;
        color: {muted};
        font-size: .8rem;
        padding: 2.5rem 0 1rem;
    }}

    div[data-testid="stMetric"] {{
        background: {surface};
        border: 1px solid {border};
        padding: 1rem;
        border-radius: 16px;
    }}

    /* Buttons */
    div.stButton > button {{
        background-color: {accent} !important;
        color: #ffffff !important;
        border: 1px solid {accent} !important;
        border-radius: 11px;
        min-height: 2.7rem;
        font-weight: 650;
    }}

    div.stButton > button p,
    div.stButton > button span {{
        color: #ffffff !important;
    }}

    div.stButton > button:hover {{
        background-color: {accent} !important;
        color: #ffffff !important;
        opacity: .85;
    }}

    /* Forms */
    div[data-testid="stForm"] {{
        background: {surface};
        border: 1px solid {border};
        padding: 1.2rem;
        border-radius: 16px;
    }}

    /* Input fields */
    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {{
        background-color: {surface} !important;
        color: {text} !important;
        border: 1px solid {border} !important;
        border-radius: 10px !important;
    }}

    .stSelectbox div[data-baseweb="select"] > div {{
        background-color: {surface} !important;
        color: {text} !important;
        border-color: {border} !important;
    }}

    .stFileUploader {{
        background: {surface};
        border: 1px solid {border};
        border-radius: 10px;
        color: {text};
    }}

    /* Labels and captions */
    .stTextInput label,
    .stTextArea label,
    .stSelectbox label,
    .stFileUploader label,
    .stCheckbox label,
    .stRadio label,
    .stCaption {{
        color: {text} !important;
    }}

    [data-testid="stMetricValue"],
    [data-testid="stMetricLabel"] {{
        color: {text} !important;
    }}

    </style>
    """, unsafe_allow_html=True)
