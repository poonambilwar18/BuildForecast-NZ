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
    font-size: 12px;
    line-height: 1.9;
}
.sidebar-meta .meta-head {
    color: #8FB6A9;
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 1.8px;
    margin-bottom: 7px;
}
.hero {
    background: linear-gradient(115deg, #101D2B 0%, #18384A 62%, #116B57 100%);
    border-radius: 20px;
    padding: 28px 32px;
    color: white;
    position: relative;
    overflow: hidden;
    margin-bottom: 22px;
    box-shadow: 0 12px 30px rgba(16,29,43,.12);
}
.hero:after {
    content: "";
    position: absolute;
    width: 270px;
    height: 270px;
    right: -65px;
    top: -125px;
    border: 1px solid rgba(255,255,255,.13);
    border-radius: 50%;
    box-shadow: 0 0 0 35px rgba(255,255,255,.035), 0 0 0 70px rgba(255,255,255,.025);
}
.hero-kicker {
    color: #8CE0BD;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2.2px;
    text-transform: uppercase;
    margin-bottom: 10px;
}
.hero h1 {
    font-family: 'Manrope', sans-serif;
    font-size: clamp(27px, 3vw, 39px);
    line-height: 1.15;
    color: #FFFFFF !important;
    font-weight: 800;
    margin: 0;
}
.hero p {
    color: #D0E0E1 !important;
    font-size: 13px;
    max-width: 700px;
    margin: 10px 0 0 0;
}
.hero-chip {
    display: inline-block;
    margin-top: 17px;
    padding: 6px 11px;
    border-radius: 30px;
    background: rgba(24,167,122,.18);
    border: 1px solid rgba(140,224,189,.28);
    color: #B8F0D6;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: .5px;
}
.section-kicker {
    color: #0B8B65;
    font-size: 10px;
    letter-spacing: 1.8px;
    font-weight: 800;
    text-transform: uppercase;
    margin-bottom: 4px;
}
.section-title {
    color: #172536;
    font-family: 'Manrope', sans-serif;
    font-size: 22px;
    font-weight: 800;
    margin: 0 0 4px 0;
}
.section-sub {
    color: #718096;
    font-size: 12px;
    margin-bottom: 15px;
}
.kpi {
    background: #FFFFFF;
    border: 1px solid #E2EAE6;
    border-radius: 15px;
    padding: 17px 18px;
    min-height: 112px;
    box-shadow: 0 4px 14px rgba(25,55,45,.035);
}
.kpi-label {
    color: #718096;
    font-size: 10px;
    letter-spacing: 1px;
    text-transform: uppercase;
    font-weight: 800;
}
.kpi-value {
    color: #172536;
    font-family: 'Manrope', sans-serif;
    font-size: 26px;
    font-weight: 800;
    margin-top: 7px;
}
.kpi-note {
    color: #0B8B65;
    font-size: 10px;
    font-weight: 600;
    margin-top: 3px;
}
.panel {
    background: #FFFFFF;
    border: 1px solid #E2EAE6;
    border-radius: 16px;
    padding: 17px 18px 8px 18px;
    box-shadow: 0 4px 14px rgba(25,55,45,.03);
}
.insight {
    background: #FFFFFF;
    border: 1px solid #E2EAE6;
    border-left: 3px solid #18A77A;
    border-radius: 12px;
    padding: 14px 15px;
    min-height: 112px;
}
.insight b {
    color: #172536;
    font-size: 12px;
}
.insight p {
    color: #718096;
    font-size: 11px;
    line-height: 1.55;
    margin: 6px 0 0 0;
}
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E2EAE6;
    border-radius: 14px;
    padding: 14px;
}
div[data-testid="stMetric"] label { color: #718096 !important; }
div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #0B7959 !important;
    font-family: 'Manrope', sans-serif;
}
.stButton button, .stDownloadButton button {
    background: #0B7959;
    color: white;
    border: 0;
    border-radius: 9px;
    font-weight: 700;
}
.stButton button:hover, .stDownloadButton button:hover {
    background: #095F47;
    color: white;
    border: 0;
}
h1, h2, h3 { color: #172536; font-family: 'Manrope', sans-serif; }
p, label { color: #344456; }
hr { border-color: #E2EAE6; }
[data-testid="stDataFrame"] {
    border: 1px solid #E2EAE6;
    border-radius: 12px;
    overflow: hidden;
}
div[data-testid="stAlert"] { border-radius: 12px; }
footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ------------------------- DATA -------------------------
@st.cache_data
def load_data():
    history = pd.read_csv(DATA_DIR / "cleaned_building_consents.csv")
    comparison = pd.read_csv(DATA_DIR / "model_comparison.csv")
    forecast = pd.read_csv(DATA_DIR / "future_forecast.csv")

    history["Date"] = pd.to_datetime(history["Date"], errors="coerce")
    forecast["Date"] = pd.to_datetime(forecast["Date"], errors="coerce")
    history["Data_value"] = pd.to_numeric(history["Data_value"], errors="coerce")
    forecast["Forecasted_Consents"] = pd.to_numeric(
        forecast["Forecasted_Consents"], errors="coerce"
    )

    for col in ["MAE", "RMSE", "MAPE"]:
        if col in comparison.columns:
            comparison[col] = pd.to_numeric(comparison[col], errors="coerce")

    history = history.dropna(subset=["Date", "Data_value"]).sort_values("Date")
    forecast = forecast.dropna(subset=["Date", "Forecasted_Consents"]).sort_values("Date")
    comparison = comparison.dropna(subset=["Model"]).copy()
    return history, comparison, forecast

try:
    history, comparison, forecast = load_data()
except Exception as exc:
    st.error(f"Could not load project data: {exc}")
    st.info("Keep app.py and all three CSV files together in the GitHub repository root.")
    st.stop()

# ------------------------- CHART HELPERS -------------------------
GREEN = "#18A77A"
DARK = "#172536"
GOLD = "#D6A64F"
TEAL = "#318A9B"

def chart_layout(fig, height=360):
    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        font=dict(family="DM Sans", color=DARK, size=11),
        margin=dict(l=18, r=18, t=38, b=18),
        hoverlabel=dict(bgcolor="#101D2B", font_color="white"),
        legend=dict(orientation="h", y=1.12, x=0)
    )
    fig.update_xaxes(showgrid=False, linecolor="#E2EAE6", tickfont=dict(color="#64748B"))
    fig.update_yaxes(gridcolor="#EDF2EF", zeroline=False, tickfont=dict(color="#64748B"))
    return fig

def section(kicker, title, subtitle=None):
    st.markdown(
        f'<div class="section-kicker">{kicker}</div>'
        f'<div class="section-title">{title}</div>'
        f'<div class="section-sub">{subtitle or ""}</div>',
        unsafe_allow_html=True
    )

def kpi_card(label, value, note):
    st.markdown(
        f'<div class="kpi"><div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div>'
        f'<div class="kpi-note">{note}</div></div>',
        unsafe_allow_html=True
    )

def panel_title(title, note=None):
    st.markdown(f"**{title}**")
    if note:
        st.caption(note)

# ------------------------- SIDEBAR -------------------------
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
      <div style="font-size:27px">🏗️</div>
      <div class="brand-name">BuildCast NZ</div>
      <div class="brand-tag">CONSTRUCTION DEMAND INTELLIGENCE</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio(
        "WORKSPACE",
        ["Executive Overview", "Historical Trends", "Forecast Intelligence",
         "Model Performance", "About Project"],
        label_visibility="visible"
    )
    st.markdown("---")
    st.markdown("""
    <div class="sidebar-meta">
      <div class="meta-head">DATA INFORMATION</div>
      🇳🇿 &nbsp; New Zealand<br>
      🏢 &nbsp; Residential Buildings<br>
      📅 &nbsp; Monthly Historical Data<br>
      📊 &nbsp; Stats NZ
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("DATA SCIENCE PORTFOLIO PROJECT")

# ------------------------- HERO -------------------------
page_intro = {
    "Executive Overview": ("MARKET PULSE / NATIONAL VIEW",
        "Construction demand, at a glance.",
        "A data-led view of New Zealand residential building consent activity, historical patterns and the next 12-month outlook."),
    "Historical Trends": ("HISTORICAL INTELLIGENCE / 1965–2026",
        "Understand the market through time.",
        "Explore long-run monthly patterns, compare periods and inspect the underlying consent history."),
    "Forecast Intelligence": ("FORWARD VIEW / 12-MONTH OUTLOOK",
        "See what the next year may hold.",
        "A seasonal baseline forecast built from historical consent patterns. Forecasts are estimates, not guarantees."),
    "Model Performance": ("MODEL LAB / VALIDATION",
        "Measure the models, not just the predictions.",
        "Compare forecasting errors across the evaluated time-series approaches using a common test period."),
    "About Project": ("PROJECT BRIEF / DATA & METHOD",
        "The thinking behind BuildCast NZ.",
        "Project scope, Stats NZ source, modelling workflow and important interpretation notes.")
}
kicker, hero_title, hero_desc = page_intro[page]
st.markdown(
    f'<div class="hero"><div class="hero-kicker">{kicker}</div>'
    f'<h1>{hero_title}</h1><p>{hero_desc}</p>'
    f'<span class="hero-chip">NEW ZEALAND &nbsp;•&nbsp; RESIDENTIAL BUILDING CONSENTS</span></div>',
    unsafe_allow_html=True
)

# =========================================================
# EXECUTIVE OVERVIEW
# =========================================================
if page == "Executive Overview":
    latest = history.iloc[-1]
    peak = history.loc[history["Data_value"].idxmax()]
    avg = history["Data_value"].mean()
    best_mape_model = (
        comparison.loc[comparison["MAPE"].idxmin(), "Model"]
        if "MAPE" in comparison.columns and comparison["MAPE"].notna().any()
        else "Not available"
    )

    section("EXECUTIVE SNAPSHOT", "National construction indicators",
            "A concise read on the latest available monthly data and long-term activity.")
    cols = st.columns(4)
    with cols[0]:
        kpi_card("Latest monthly consents", f'{latest["Data_value"]:,.0f}',
                 latest["Date"].strftime("%B %Y"))
    with cols[1]:
        kpi_card("Long-run monthly average", f"{avg:,.0f}",
                 "Across all available records")
    with cols[2]:
        kpi_card("Peak monthly consents", f'{peak["Data_value"]:,.0f}',
                 peak["Date"].strftime("%B %Y"))
    with cols[3]:
        kpi_card("Historical observations", f"{len(history):,}",
                 "Monthly records in dataset")

    st.markdown("<br>", unsafe_allow_html=True)
    left, right = st.columns([1.55, 1])
    with left:
        with st.container(border=True):
            panel_title("Residential building consent activity",
                        "Monthly national series • Stats NZ")
            fig = px.area(history, x="Date", y="Data_value")
            fig.update_traces(line_color=GREEN, line_width=2,
                              fillcolor="rgba(24,167,122,0.13)",
                              hovertemplate="%{x|%b %Y}<br>Consents: %{y:,.0f}<extra></extra>")
            chart_layout(fig, 380)
            st.plotly_chart(fig, use_container_width=True)
    with right:
        with st.container(border=True):
            panel_title("Model accuracy comparison",
                        "Lower MAPE indicates lower percentage error")
            if "MAPE" in comparison.columns:
                mc = comparison.sort_values("MAPE")
                fig = px.bar(mc, x="MAPE", y="Model", orientation="h",
                             text="MAPE", color_discrete_sequence=[GREEN])
                fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside",
                                  cliponaxis=False)
                chart_layout(fig, 380)
                fig.update_layout(showlegend=False, xaxis_title="MAPE (%)", yaxis_title="")
                st.plotly_chart(fig, use_container_width=True)

    with st.container(border=True):
        panel_title("12-month construction demand outlook",
                    "Seasonal Naive forecast • October 2026 to September 2027")
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=forecast["Date"], y=forecast["Forecasted_Consents"],
            mode="lines+markers", name="Forecast",
            line=dict(color=GOLD, width=3),
            marker=dict(size=8, color=GOLD),
            fill="tozeroy", fillcolor="rgba(214,166,79,0.12)"
        ))
        chart_layout(fig, 310)
        fig.update_layout(showlegend=False, yaxis_title="Forecasted consents", xaxis_title="")
        st.plotly_chart(fig, use_container_width=True)

    section("WHAT THE DATA SAYS", "Signals to take into the next decision",
            "High-level observations generated from the supplied project outputs.")
    a, b, c = st.columns(3)
    with a:
        st.markdown(f'<div class="insight"><b>📈 Long-run evidence</b><p>{len(history):,} monthly observations provide a historical view spanning {history["Date"].min().year} to {history["Date"].max().year}.</p></div>', unsafe_allow_html=True)
    with b:
        st.markdown(f'<div class="insight"><b>🎯 Lowest MAPE model</b><p>{best_mape_model} recorded the lowest MAPE among the models in the comparison file.</p></div>', unsafe_allow_html=True)
    with c:
        st.markdown(f'<div class="insight"><b>🔭 Forecast horizon</b><p>The project produces {len(forecast)} monthly forecast estimates for the upcoming planning horizon.</p></div>', unsafe_allow_html=True)
    st.warning("Building consents represent approvals, not completed buildings. Forecast values are estimates and may differ from actual outcomes.")

# =========================================================
# HISTORICAL TRENDS
# =========================================================
elif page == "Historical Trends":
    section("HISTORICAL EXPLORER", "A long view of residential construction",
            "Choose a period to investigate monthly activity and annual totals.")
    min_date = history["Date"].min().date()
    max_date = history["Date"].max().date()
    d1, d2 = st.columns(2)
    with d1:
        start_date = st.date_input("From", value=min_date, min_value=min_date, max_value=max_date)
    with d2:
        end_date = st.date_input("To", value=max_date, min_value=min_date, max_value=max_date)

    if start_date > end_date:
        st.error("The start date must be earlier than or equal to the end date.")
    else:
        selected = history[
            (history["Date"].dt.date >= start_date) &
            (history["Date"].dt.date <= end_date)
        ].copy()
        if selected.empty:
            st.info("No observations found for the selected date range.")
        else:
            x1, x2, x3 = st.columns(3)
            x1.metric("Months selected", f"{len(selected):,}")
            x2.metric("Average per month", f'{selected["Data_value"].mean():,.0f}')
            x3.metric("Highest month", f'{selected["Data_value"].max():,.0f}')
            with st.container(border=True):
                panel_title("Monthly consent movement", "The full monthly series for the selected period")
                fig = px.line(selected, x="Date", y="Data_value")
                fig.update_traces(line_color=GREEN, line_width=2,
                                  hovertemplate="%{x|%b %Y}<br>Consents: %{y:,.0f}<extra></extra>")
                chart_layout(fig, 390)
                fig.update_layout(yaxis_title="Building consents", xaxis_title="")
                st.plotly_chart(fig, use_container_width=True)

            yearly = selected.assign(Year=selected["Date"].dt.year).groupby("Year", as_index=False)["Data_value"].sum()
            with st.container(border=True):
                panel_title("Annual consent volume", "Sum of monthly observations within each calendar year")
                fig = px.bar(yearly, x="Year", y="Data_value", color_discrete_sequence=[TEAL])
                fig.update_traces(hovertemplate="Year: %{x}<br>Total: %{y:,.0f}<extra></extra>")
                chart_layout(fig, 330)
                fig.update_layout(showlegend=False, yaxis_title="Total consents", xaxis_title="")
                st.plotly_chart(fig, use_container_width=True)

            st.markdown("#### Historical records")
            display = selected.sort_values("Date", ascending=False).copy()
            display["Date"] = display["Date"].dt.strftime("%B %Y")
            display = display.rename(columns={"Date": "Month", "Data_value": "Building consents"})
            display = display.loc[:, ~display.columns.duplicated()].copy()
            st.dataframe(display, use_container_width=True, hide_index=True)
            st.download_button("Download selected history", selected.to_csv(index=False),
                               file_name="buildcast_historical_data.csv", mime="text/csv")

# =========================================================
# FORECAST INTELLIGENCE
# =========================================================
elif page == "Forecast Intelligence":
    section("FORECAST STUDIO", "The next 12 months",
            "Explore the Seasonal Naive forecast and inspect each monthly estimate.")
    total = forecast["Forecasted_Consents"].sum()
    mean_val = forecast["Forecasted_Consents"].mean()
    max_row = forecast.loc[forecast["Forecasted_Consents"].idxmax()]
    f1, f2, f3 = st.columns(3)
    f1.metric("Forecast months", f"{len(forecast)}")
    f2.metric("Average monthly estimate", f"{mean_val:,.0f}")
    f3.metric("Highest monthly estimate", f'{max_row["Forecasted_Consents"]:,.0f}',
              max_row["Date"].strftime("%B %Y"))
    with st.container(border=True):
        panel_title("Forecast trajectory", "Monthly forecast estimates")
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=forecast["Date"], y=forecast["Forecasted_Consents"],
            mode="lines+markers+text", text=forecast["Forecasted_Consents"].round(0).astype(int),
            textposition="top center", name="Forecast",
            line=dict(color=GREEN, width=3), marker=dict(color=GREEN, size=9),
            fill="tozeroy", fillcolor="rgba(24,167,122,0.10)"
        ))
        chart_layout(fig, 420)
        fig.update_layout(showlegend=False, yaxis_title="Forecasted consents", xaxis_title="")
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Monthly forecast schedule")
    ft = forecast.copy()
    ft["Date"] = ft["Date"].dt.strftime("%B %Y")
    ft["Forecasted_Consents"] = ft["Forecasted_Consents"].round(0).astype(int)
    ft = ft.rename(columns={"Date": "Forecast month", "Forecasted_Consents": "Estimated consents"})
    st.dataframe(ft, use_container_width=True, hide_index=True)
    st.download_button("Download forecast data", forecast.to_csv(index=False),
                       file_name="buildcast_12_month_forecast.csv", mime="text/csv")
    st.info("The selected Seasonal Naive baseline repeats the latest 12-month seasonal pattern. It is a simple benchmark, not a guarantee of future construction activity.")

# =========================================================
# MODEL PERFORMANCE
# =========================================================
elif page == "Model Performance":
    section("MODEL VALIDATION", "Compare forecasting approaches",
            "All models are compared using the evaluation metrics saved in model_comparison.csv.")
    required = {"Model", "MAE", "RMSE", "MAPE"}
    if not required.issubset(set(comparison.columns)):
        st.error("The model comparison CSV must contain Model, MAE, RMSE and MAPE columns.")
    else:
        valid = comparison.dropna(subset=["MAE", "RMSE", "MAPE"]).copy()
        best_mae = valid.loc[valid["MAE"].idxmin()]
        best_rmse = valid.loc[valid["RMSE"].idxmin()]
        best_mape = valid.loc[valid["MAPE"].idxmin()]
        q1, q2, q3 = st.columns(3)
        q1.metric("Lowest MAE", f'{best_mae["MAE"]:,.2f}', str(best_mae["Model"]))
        q2.metric("Lowest RMSE", f'{best_rmse["RMSE"]:,.2f}', str(best_rmse["Model"]))
        q3.metric("Lowest MAPE", f'{best_mape["MAPE"]:.2f}%', str(best_mape["Model"]))
        st.markdown("<br>", unsafe_allow_html=True)
        left, right = st.columns(2)
        with left:
            with st.container(border=True):
                panel_title("Mean Absolute Error", "Average absolute prediction error")
                fig = px.bar(valid.sort_values("MAE"), x="MAE", y="Model",
                             orientation="h", text="MAE", color_discrete_sequence=[GREEN])
                fig.update_traces(texttemplate="%{text:,.1f}", textposition="outside", cliponaxis=False)
                chart_layout(fig, 330)
                fig.update_layout(showlegend=False, xaxis_title="MAE", yaxis_title="")
                st.plotly_chart(fig, use_container_width=True)
        with right:
            with st.container(border=True):
                panel_title("Root Mean Squared Error", "Penalises larger prediction errors more heavily")
                fig = px.bar(valid.sort_values("RMSE"), x="RMSE", y="Model",
                             orientation="h", text="RMSE", color_discrete_sequence=[TEAL])
                fig.update_traces(texttemplate="%{text:,.1f}", textposition="outside", cliponaxis=False)
                chart_layout(fig, 330)
                fig.update_layout(showlegend=False, xaxis_title="RMSE", yaxis_title="")
                st.plotly_chart(fig, use_container_width=True)
        with st.container(border=True):
            panel_title("Mean Absolute Percentage Error", "Percentage-based forecast error • lower is better")
            fig = px.bar(valid.sort_values("MAPE"), x="Model", y="MAPE",
                         text="MAPE", color_discrete_sequence=[GOLD])
            fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
            chart_layout(fig, 330)
            fig.update_layout(showlegend=False, yaxis_title="MAPE (%)", xaxis_title="")
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("#### Full model comparison")
        st.dataframe(comparison.round(3), use_container_width=True, hide_index=True)
        st.caption("Lower MAE, RMSE and MAPE indicate lower error. Different metrics can identify different best-performing models.")

# =========================================================
# ABOUT PROJECT
# =========================================================
elif page == "About Project":
    section("PROJECT PROFILE", "About BuildCast NZ",
            "A Data Science portfolio project focused on residential construction demand intelligence.")
    st.markdown("""
    <div class="panel">
      <div class="section-kicker">PROJECT PURPOSE</div>
      <div style="font-family:Manrope;font-size:20px;font-weight:800;color:#172536;margin:7px 0">
        Turning historical building consent data into a forward-looking view.
      </div>
      <div style="font-size:13px;color:#718096;line-height:1.8">
        BuildCast NZ analyses monthly New Zealand residential building consents,
        explores long-term patterns, evaluates time-series forecasting approaches
        and presents a 12-month baseline forecast in an interactive dashboard.
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    a, b = st.columns(2)
    with a:
        with st.container(border=True):
            st.markdown("#### Project objectives")
            st.markdown("""
            - Analyse historical residential building consent activity.
            - Identify long-term and seasonal patterns.
            - Compare forecasting models using MAE, RMSE and MAPE.
            - Generate a 12-month forecast.
            - Communicate results through an interactive dashboard.
            """)
    with b:
        with st.container(border=True):
            st.markdown("#### Dataset profile")
            st.write("**Source:** Statistics New Zealand (Stats NZ)")
            st.write(f"**Observations:** {len(history):,} monthly records")
            st.write(f"**Period:** {history['Date'].min():%B %Y} – {history['Date'].max():%B %Y}")
            st.write("**Geography:** New Zealand")
            st.write("**Series:** Residential buildings – New")
            st.write("**Measure:** Number of building consents")

    with st.container(border=True):
        st.markdown("#### Forecasting workflow")
        st.markdown("""
        **01 — Data preparation**  
        Select the national residential new building consents series and prepare monthly observations.

        **02 — Exploratory analysis**  
        Review long-term movement, monthly variation and historical patterns.

        **03 — Model evaluation**  
        Compare ARIMA, SARIMA, Prophet and Seasonal Naive using a held-out test period.

        **04 — Forecast generation**  
        Use the selected Seasonal Naive baseline to produce the next 12 monthly estimates.

        **05 — Communication**  
        Present historical trends, forecast results and model evaluation in this dashboard.
        """)
    with st.container(border=True):
        st.markdown("#### Important interpretation notes")
        st.warning("Building consents measure approvals. They do not represent completed buildings or construction starts.")
        st.write("Forecasts are based on historical patterns and do not account for every economic, regulatory or market factor. Treat outputs as estimates rather than guarantees.")
        st.markdown("[Open Stats NZ CSV downloads](https://www.stats.govt.nz/large-datasets/csv-files-for-download/)")

# ------------------------- FOOTER -------------------------
st.markdown("""
<hr>
<div style="text-align:center;padding:12px 0 4px 0">
  <div style="font-family:Manrope;font-weight:800;letter-spacing:1px;color:#172536">BUILDCAST NZ</div>
  <div style="font-size:10px;color:#84939D;letter-spacing:1px;margin-top:4px">
    CONSTRUCTION DEMAND INTELLIGENCE &nbsp; • &nbsp; DATA SCIENCE PORTFOLIO PROJECT
  </div>
  <div style="font-size:10px;color:#A0ADB4;margin-top:5px">Data source: Statistics New Zealand (Stats NZ)</div>
</div>
""", unsafe_allow_html=True)
