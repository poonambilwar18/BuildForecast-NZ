from pathlib import Path
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# BUILDCAST NZ | Construction Demand Intelligence
# =========================================================
st.set_page_config(
    page_title="BuildCast NZ | Construction Intelligence",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent

def load_csv(filename):
    path = BASE_DIR / filename
    if not path.exists():
        st.error(f"Required file not found: {filename}. Keep this CSV in the same folder as app.py.")
        st.stop()
    try:
        return pd.read_csv(path)
    except Exception as exc:
        st.error(f"Could not read {filename}: {exc}")
        st.stop()

historical = load_csv("cleaned_building_consents.csv")
forecast = load_csv("future_forecast.csv")
models = load_csv("model_comparison.csv")

def find_col(df, candidates):
    lower_map = {str(c).strip().lower(): c for c in df.columns}
    for candidate in candidates:
        if candidate.lower() in lower_map:
            return lower_map[candidate.lower()]
    for c in df.columns:
        normalized = str(c).strip().lower().replace(" ", "_")
        if normalized in [x.lower().replace(" ", "_") for x in candidates]:
            return c
    return None

# Standardize historical data without assuming the CSV's exact capitalization.
h_date = find_col(historical, ["Date", "Period", "Month", "date"])
h_value = find_col(historical, ["Data_value", "Building consents", "Building_Consents", "Value", "Consents"])
if h_date is None or h_value is None:
    st.error(f"Historical CSV needs a date column and a consent-value column. Found: {list(historical.columns)}")
    st.stop()

hist = historical[[h_date, h_value]].copy()
hist.columns = ["Date", "Consents"]
hist["Date"] = pd.to_datetime(hist["Date"], errors="coerce")
hist["Consents"] = pd.to_numeric(hist["Consents"], errors="coerce")
hist = hist.dropna(subset=["Date", "Consents"]).sort_values("Date").reset_index(drop=True)
if hist.empty:
    st.error("No valid historical date/value rows were found in cleaned_building_consents.csv.")
    st.stop()

f_date = find_col(forecast, ["Date", "Period", "Month", "date"])
f_value = find_col(forecast, ["Forecasted_Consents", "Forecasted Consents", "Forecast", "Predicted", "yhat"])
if f_date is None or f_value is None:
    st.error(f"Forecast CSV needs a date column and a forecast-value column. Found: {list(forecast.columns)}")
    st.stop()

fc = forecast[[f_date, f_value]].copy()
fc.columns = ["Date", "Forecast"]
fc["Date"] = pd.to_datetime(fc["Date"], errors="coerce")
fc["Forecast"] = pd.to_numeric(fc["Forecast"], errors="coerce")
fc = fc.dropna(subset=["Date", "Forecast"]).sort_values("Date").reset_index(drop=True)

# Model comparison columns
m_model = find_col(models, ["Model", "Algorithm", "Model_Name"])
m_mae = find_col(models, ["MAE"])
m_rmse = find_col(models, ["RMSE"])
m_mape = find_col(models, ["MAPE"])
if m_model is None:
    m_model = models.columns[0]
model_df = models.copy()
rename_map = {m_model: "Model"}
if m_mae is not None: rename_map[m_mae] = "MAE"
if m_rmse is not None: rename_map[m_rmse] = "RMSE"
if m_mape is not None: rename_map[m_mape] = "MAPE"
model_df = model_df.rename(columns=rename_map)
for metric in ["MAE", "RMSE", "MAPE"]:
    if metric in model_df.columns:
        model_df[metric] = pd.to_numeric(
            model_df[metric].astype(str).str.replace("%", "", regex=False).str.replace(",", "", regex=False),
            errors="coerce"
        )

# Theme and components
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
:root { --navy:#101D2B; --panel:#172A3B; --muted:#9BAFC0; --green:#32C995; --line:rgba(148,163,184,.18); }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background:linear-gradient(145deg,#0B1622 0%,#101E2D 55%,#111F2C 100%); color:#F4F7FA; }
[data-testid="stSidebar"] { background:#0B1520; border-right:1px solid rgba(148,163,184,.15); }
[data-testid="stSidebar"] * { color:#EAF1F6; }
.block-container { padding-top:1.5rem; padding-bottom:3rem; max-width:1500px; }
h1,h2,h3 { font-family:'Manrope',sans-serif !important; color:#F6F9FC !important; }
p, label, span { color:inherit; }
.hero { background:linear-gradient(115deg,#18364A 0%,#153A3B 100%); border:1px solid rgba(74,222,170,.22); border-radius:22px; padding:28px 30px; margin-bottom:22px; box-shadow:0 18px 50px rgba(0,0,0,.18); }
.eyebrow { color:#62E0B2; letter-spacing:2px; font-size:11px; font-weight:800; text-transform:uppercase; }
.hero-title { font-family:'Manrope',sans-serif; font-size:34px; line-height:1.15; font-weight:800; color:#FFFFFF; margin:8px 0 7px; }
.hero-sub { color:#C0D1DC; font-size:14px; max-width:760px; }
.section-kicker { color:#5DDBAC; font-size:11px; font-weight:800; letter-spacing:1.8px; text-transform:uppercase; margin:5px 0 5px; }
.section-title { font-family:'Manrope',sans-serif; font-size:24px; font-weight:800; color:#F5F8FB; margin:0 0 5px; }
.section-desc { color:#9FB1C1; font-size:13px; margin-bottom:18px; }
.metric-card { background:linear-gradient(145deg,#1A3042,#152737); border:1px solid rgba(148,163,184,.16); border-radius:17px; padding:18px 19px; min-height:122px; }
.metric-label { color:#AFC0CE; font-size:12px; font-weight:600; margin-bottom:11px; }
.metric-value { color:#FFFFFF; font-family:'Manrope',sans-serif; font-size:27px; font-weight:800; line-height:1.1; }
.metric-note { color:#55D6A5; font-size:11px; margin-top:9px; }
.info-card { background:#172A3B; border:1px solid rgba(148,163,184,.15); border-radius:16px; padding:18px 20px; height:100%; }
.info-title { color:#F5F8FB; font-weight:700; font-size:14px; margin-bottom:7px; }
.info-text { color:#AFC0CE; font-size:12px; line-height:1.65; }
.pill { display:inline-block; background:rgba(50,201,149,.12); color:#63E2B5; border:1px solid rgba(50,201,149,.25); border-radius:30px; padding:5px 10px; font-size:10px; font-weight:700; letter-spacing:.5px; }
div[data-testid="stPlotlyChart"] { background:#172A3B; border:1px solid rgba(148,163,184,.12); border-radius:16px; padding:10px 8px 0; }
div[data-testid="stDataFrame"] { border:1px solid rgba(148,163,184,.15); border-radius:12px; overflow:hidden; }
.stDownloadButton button { background:#24B985; color:#071B17; border:0; border-radius:10px; font-weight:700; }
.stDownloadButton button:hover { background:#51D8A8; color:#071B17; }
hr { border-color:rgba(148,163,184,.16); }
small { color:#9FB1C1; }
</style>
""", unsafe_allow_html=True)

PLOT_LAYOUT = dict(
    paper_bgcolor="#172A3B",
    plot_bgcolor="#172A3B",
    font=dict(color="#DCE6EE", family="DM Sans"),
    margin=dict(l=25, r=20, t=48, b=35),
    xaxis=dict(gridcolor="rgba(148,163,184,.12)", zerolinecolor="rgba(148,163,184,.12)"),
    yaxis=dict(gridcolor="rgba(148,163,184,.12)", zerolinecolor="rgba(148,163,184,.12)"),
    legend=dict(orientation="h", y=1.12, x=0),
)

def section_header(kicker, title, description):
    st.markdown(
        f'<div class="section-kicker">{kicker}</div><div class="section-title">{title}</div><div class="section-desc">{description}</div>',
        unsafe_allow_html=True
    )

def metric(label, value, note):
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>',
        unsafe_allow_html=True
    )

def fmt_num(value):
    return f"{value:,.0f}"

# Sidebar
with st.sidebar:
    st.markdown('<div style="font-family:Manrope;font-size:21px;font-weight:800;letter-spacing:.5px;">🏗️ BUILDCAST <span style="color:#45D6A1">NZ</span></div>', unsafe_allow_html=True)
    st.markdown('<div style="font-size:10px;color:#8FA6B8;letter-spacing:1.6px;font-weight:700;margin:2px 0 22px;">CONSTRUCTION INTELLIGENCE</div>', unsafe_allow_html=True)
    page = st.radio(
        "NAVIGATION",
        ["Executive Overview", "Historical Trends", "Forecast Intelligence", "Model Performance", "Data Explorer", "About Project"],
        label_visibility="visible"
    )
    st.markdown("---")
    st.markdown("**DATA SNAPSHOT**")
    st.caption(f"Historical coverage: {hist['Date'].min():%b %Y} – {hist['Date'].max():%b %Y}")
    st.caption(f"Historical observations: {len(hist):,}")
    st.caption(f"Forecast horizon: {len(fc)} months")
    st.markdown("---")
    st.markdown('<span class="pill">STATS NZ · NEW ZEALAND</span>', unsafe_allow_html=True)
    st.caption("Portfolio project · Time-series forecasting")

# Header
st.markdown("""
<div class="hero">
  <div class="eyebrow">NEW ZEALAND · RESIDENTIAL CONSTRUCTION</div>
  <div class="hero-title">BuildCast NZ</div>
  <div style="font-size:15px;font-weight:700;color:#70E2B9;margin-bottom:9px;">Construction Demand Intelligence Platform</div>
  <div class="hero-sub">Explore historical building consent activity, understand long-term demand patterns and review a 12-month forecast powered by time-series modelling.</div>
</div>
""", unsafe_allow_html=True)

latest_date = hist["Date"].max()
latest_value = hist.loc[hist["Date"].idxmax(), "Consents"]
avg_value = hist["Consents"].mean()
total_records = len(hist)
forecast_avg = fc["Forecast"].mean() if not fc.empty else np.nan

if page == "Executive Overview":
    section_header("01 / EXECUTIVE BRIEFING", "Construction market at a glance", "A high-level view of New Zealand residential building consent activity and the model's forward outlook.")
    c1,c2,c3,c4 = st.columns(4)
    with c1: metric("HISTORICAL OBSERVATIONS", f"{total_records:,}", "Monthly data points")
    with c2: metric("LATEST MONTHLY CONSENTS", fmt_num(latest_value), latest_date.strftime("%B %Y"))
    with c3: metric("LONG-RUN MONTHLY AVERAGE", fmt_num(avg_value), "Across available history")
    with c4: metric("FORECAST MONTHLY AVERAGE", fmt_num(forecast_avg) if pd.notna(forecast_avg) else "—", "Next forecast period")

    st.markdown("")
    left,right = st.columns([1.65,1])
    with left:
        st.markdown("**Historical consent activity**")
        fig = px.area(hist, x="Date", y="Consents")
        fig.update_traces(line=dict(color="#42D5A0",width=2), fillcolor="rgba(50,201,149,.16)", hovertemplate="%{x|%b %Y}<br>Consents: %{y:,.0f}<extra></extra>")
        fig.update_layout(**PLOT_LAYOUT, height=350, yaxis_title="Number of consents", xaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("**Forecast snapshot**")
        if not fc.empty:
            fig2 = go.Figure()
            fig2.add_trace(go.Scatter(x=fc["Date"], y=fc["Forecast"], mode="lines+markers", name="Forecast", line=dict(color="#42D5A0",width=3), marker=dict(size=6)))
            fig2.update_layout(**PLOT_LAYOUT, height=350, yaxis_title="Forecast consents", xaxis_title="", showlegend=False)
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("No forecast rows available.")
    a,b,c = st.columns(3)
    with a:
        st.markdown('<div class="info-card"><div class="info-title">What this dashboard covers</div><div class="info-text">Historical monthly residential building consents, trend exploration, model evaluation and a forward-looking forecast.</div></div>', unsafe_allow_html=True)
    with b:
        st.markdown('<div class="info-card"><div class="info-title">Forecast interpretation</div><div class="info-text">Forecast values are model-based estimates of future consent activity. They are not a guarantee of actual construction or completed buildings.</div></div>', unsafe_allow_html=True)
    with c:
        st.markdown('<div class="info-card"><div class="info-title">Decision support</div><div class="info-text">Use long-term patterns and forecast direction as supporting context when exploring construction demand.</div></div>', unsafe_allow_html=True)

elif page == "Historical Trends":
    section_header("02 / MARKET HISTORY", "Understand the historical cycle", "Explore monthly consent volumes, compare periods and identify high- and low-activity points in the dataset.")
    min_date, max_date = hist["Date"].min().date(), hist["Date"].max().date()
    date_range = st.date_input("Select historical date range", value=(min_date,max_date), min_value=min_date, max_value=max_date)
    view = hist.copy()
    if isinstance(date_range, (tuple,list)) and len(date_range) == 2:
        view = view[(view["Date"].dt.date >= date_range[0]) & (view["Date"].dt.date <= date_range[1])]
    if view.empty:
        st.warning("No observations in this date range.")
    else:
        peak = view.loc[view["Consents"].idxmax()]
        low = view.loc[view["Consents"].idxmin()]
        c1,c2,c3 = st.columns(3)
        with c1: metric("PERIOD AVERAGE", fmt_num(view["Consents"].mean()), "Monthly average")
        with c2: metric("HIGHEST MONTH", fmt_num(peak["Consents"]), peak["Date"].strftime("%B %Y"))
        with c3: metric("LOWEST MONTH", fmt_num(low["Consents"]), low["Date"].strftime("%B %Y"))
        fig = px.line(view, x="Date", y="Consents", markers=False)
        fig.update_traces(line=dict(color="#42D5A0",width=2.5), hovertemplate="%{x|%B %Y}<br>%{y:,.0f} consents<extra></extra>")
        fig.update_layout(**PLOT_LAYOUT, height=410, xaxis_title="", yaxis_title="Building consents")
        st.plotly_chart(fig, use_container_width=True)
        yearly = (
            view.assign(Year=view["Date"].dt.year)
            .groupby("Year", as_index=False)
            .agg(
                **{
                    "Total Consents": ("Consents", "sum"),
                    "Monthly Average": ("Consents", "mean"),
                    "Months": ("Consents", "count"),
                }
            )
        )
        yearly["Total Consents"] = yearly["Total Consents"].round(0).astype(int)
        yearly["Monthly Average"] = yearly["Monthly Average"].round(1)
        st.markdown("**Year-by-year summary**")
        st.dataframe(yearly, use_container_width=True, hide_index=True)
        st.download_button("Download historical selection", view.to_csv(index=False).encode("utf-8"), "historical_selection.csv", "text/csv")

elif page == "Forecast Intelligence":
    section_header("03 / FORWARD OUTLOOK", "Forecast intelligence", "Review the next 12 months of estimated residential building consent activity.")
    if fc.empty:
        st.warning("Forecast data is empty.")
    else:
        f_avg = fc["Forecast"].mean()
        f_max = fc.loc[fc["Forecast"].idxmax()]
        f_min = fc.loc[fc["Forecast"].idxmin()]
        c1,c2,c3 = st.columns(3)
        with c1: metric("AVERAGE FORECAST", fmt_num(f_avg), "Per month")
        with c2: metric("HIGHEST FORECAST", fmt_num(f_max["Forecast"]), f_max["Date"].strftime("%B %Y"))
        with c3: metric("LOWEST FORECAST", fmt_num(f_min["Forecast"]), f_min["Date"].strftime("%B %Y"))
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=hist.tail(36)["Date"], y=hist.tail(36)["Consents"], name="Recent actuals", mode="lines", line=dict(color="#9CB0C0",width=2)))
        fig.add_trace(go.Scatter(x=fc["Date"], y=fc["Forecast"], name="Forecast", mode="lines+markers", line=dict(color="#42D5A0",width=3,dash="solid"), marker=dict(size=7)))
        fig.add_vline(x=latest_date, line_dash="dot", line_color="#71879A")
        fig.update_layout(**PLOT_LAYOUT, height=420, xaxis_title="", yaxis_title="Building consents")
        st.plotly_chart(fig, use_container_width=True)
        table = fc.copy()
        table["Date"] = table["Date"].dt.strftime("%B %Y")
        table["Forecast"] = table["Forecast"].round(0).astype(int)
        st.markdown("**Monthly forecast schedule**")
        st.dataframe(table.rename(columns={"Date":"Forecast Month","Forecast":"Estimated Consents"}), use_container_width=True, hide_index=True)
        st.download_button("Download forecast data", fc.to_csv(index=False).encode("utf-8"), "future_forecast.csv", "text/csv")
        st.caption("Forecasts are estimates based on historical patterns. Actual consent activity may differ due to economic, policy, supply and market conditions.")

elif page == "Model Performance":
    section_header("04 / MODEL EVALUATION", "Compare forecasting approaches", "Evaluate the time-series models using the metrics saved in the project results.")
    if model_df.empty:
        st.warning("Model comparison file contains no rows.")
    else:
        st.markdown("**Model comparison table**")
        st.dataframe(model_df, use_container_width=True, hide_index=True)
        metric_cols = [c for c in ["MAE","RMSE","MAPE"] if c in model_df.columns and model_df[c].notna().any()]
        if metric_cols:
            selected_metric = st.selectbox("Choose evaluation metric", metric_cols, index=0)
            plot_df = model_df.dropna(subset=[selected_metric]).sort_values(selected_metric)
            fig = px.bar(plot_df, x="Model", y=selected_metric, text=selected_metric)
            fig.update_traces(marker_color="#35C995", texttemplate="%{text:,.2f}", textposition="outside", cliponaxis=False)
            fig.update_layout(**PLOT_LAYOUT, height=390, xaxis_title="", yaxis_title=selected_metric, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
            st.caption("For MAE, RMSE and MAPE, lower values indicate smaller forecast errors. Compare models using the same test period and evaluation setup.")
        st.download_button("Download model comparison", model_df.to_csv(index=False).encode("utf-8"), "model_comparison.csv", "text/csv")

elif page == "Data Explorer":
    section_header("05 / DATA EXPLORER", "Explore the underlying dataset", "Filter, inspect and export the cleaned monthly observations used in this dashboard.")
    search_col1, search_col2 = st.columns([1,1])
    with search_col1:
        year_options = ["All years"] + sorted(hist["Date"].dt.year.astype(str).unique().tolist(), reverse=True)
        chosen_year = st.selectbox("Filter by year", year_options)
    with search_col2:
        sort_order = st.selectbox("Sort records", ["Newest first","Oldest first"])
    data_view = hist.copy()
    if chosen_year != "All years":
        data_view = data_view[data_view["Date"].dt.year.astype(str) == chosen_year]
    data_view = data_view.sort_values("Date", ascending=(sort_order == "Oldest first"))
    display = data_view.copy()
    display["Date"] = display["Date"].dt.strftime("%B %Y")
    display["Consents"] = display["Consents"].round(0).astype(int)
    st.markdown(f"**{len(display):,} records found**")
    st.dataframe(display.rename(columns={"Date":"Month","Consents":"Building Consents"}), use_container_width=True, hide_index=True)
    st.download_button("Export filtered data as CSV", data_view.to_csv(index=False).encode("utf-8"), "buildcast_filtered_data.csv", "text/csv")

elif page == "About Project":
    section_header("06 / PROJECT INFORMATION", "From public data to demand insight", "Project background, data scope, methodology and important interpretation notes.")
    c1,c2 = st.columns(2)
    with c1:
        st.markdown('<div class="info-card"><div class="info-title">Project objective</div><div class="info-text">Build an end-to-end time-series forecasting dashboard to explore New Zealand residential building consent activity and communicate future demand estimates in an accessible format.</div></div>', unsafe_allow_html=True)
        st.markdown("")
        st.markdown('<div class="info-card"><div class="info-title">Data scope</div><div class="info-text">Country: New Zealand<br>Category: Residential buildings<br>Measure: Monthly building consents<br>Source: Stats NZ public data</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="info-card"><div class="info-title">Workflow</div><div class="info-text">Data collection → Data cleaning → Exploratory analysis → Time-series modelling → Model evaluation → Forecast generation → Streamlit dashboard deployment.</div></div>', unsafe_allow_html=True)
        st.markdown("")
        st.markdown('<div class="info-card"><div class="info-title">Technology stack</div><div class="info-text">Python · Pandas · NumPy · Plotly · Time-series forecasting · Streamlit · GitHub</div></div>', unsafe_allow_html=True)
    st.markdown("### Important data interpretation")
    st.info("Building consents represent approvals to build, not the number of buildings completed. Forecasts are estimates and should be interpreted alongside economic conditions, interest rates, construction costs and policy changes.")
    st.markdown("### Data source")
    st.markdown("[Stats NZ – CSV files for download](https://www.stats.govt.nz/large-datasets/csv-files-for-download/)")

st.markdown("---")
st.markdown(
    '<div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;color:#8FA4B5;font-size:11px;"><span>BUILDCAST NZ · CONSTRUCTION DEMAND INTELLIGENCE</span><span>Data-driven insights · Forecasts are estimates</span></div>',
    unsafe_allow_html=True
)
