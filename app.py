





import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =========================================================
# BUILDCAST NZ | CONSTRUCTION DEMAND INTELLIGENCE
# =========================================================
st.set_page_config(
    page_title="BuildCast NZ | Construction Demand Intelligence",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR

# ------------------------- THEME -------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #101D2B;
    --navy2: #172A3D;
    --green: #18A77A;
    --green2: #0B7959;
    --mint: #DDF5EB;
    --ink: #172536;
    --muted: #718096;
    --paper: #F4F7F6;
    --line: #E2EAE6;
}
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background: var(--paper);
    color: var(--ink);
}
[data-testid="stHeader"] { background: rgba(244,247,246,0.92); }
.block-container {
    padding-top: 1.6rem;
    padding-bottom: 2.5rem;
    max-width: 1450px;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101D2B 0%, #172F3C 100%);
    border-right: 1px solid #243D4C;
}
[data-testid="stSidebar"] * { color: #EAF4F0 !important; }
[data-testid="stSidebar"] .stRadio > label {
    color: #8EAAA4 !important;
    font-size: 10px !important;
    font-weight: 800 !important;
    letter-spacing: 2px;
    text-transform: uppercase;
}
[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 10px 12px;
    border-radius: 9px;
    margin: 3px 0;
    transition: background .2s ease;
}
[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(24,167,122,.16);
}
[data-testid="stSidebar"] div[role="radiogroup"] label p {
    font-size: 13px;
    font-weight: 600;
}
.sidebar-brand {
    padding: 10px 0 18px 0;
}
.sidebar-brand .brand-name {
    font-family: 'Manrope', sans-serif;
    font-size: 23px;
    line-height: 1.15;
    font-weight: 800;
    color: #FFFFFF;
}
.sidebar-brand .brand-tag {
    color: #8FB6A9;
    font-size: 9px;
    letter-spacing: 2.1px;
    font-weight: 800;
    margin-top: 7px;
}
.sidebar-meta {
    border: 1px solid rgba(205,230,220,.16);
    background: rgba(255,255,255,.045);
    border-radius: 12px;
    padding: 13px;
    margin-top: 8px;




