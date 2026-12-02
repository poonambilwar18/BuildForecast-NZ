
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="BuildCast NZ | Analytics",
    page_icon="🏗️",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR
# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F0F4F1;
    color: #1D3028;
}

/* Main text */
.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stApp .stMarkdown {
    color: #263B32;
}

/* Headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #173D30 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #142820;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] div {
    color: #FFFFFF !important;
}

/* Sidebar navigation */
[data-testid="stSidebar"] input {
    color: #173D30 !important;
}

/* KPI cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 20px;
    border: 1px solid #D7E5DC;
    border-top: 4px solid #07865D;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #53685D !important;
}

div[data-testid="stMetricValue"] {
    color: #087F5B !important;
}

/* Charts */
div[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    border: 1px solid #D7E5DC;
    border-radius: 12px;
    padding: 10px;
}

/* Input fields */
.stDateInput label {
    color: #263B32 !important;
}

.stDateInput input {
    color: #173D30 !important;
    background-color: #FFFFFF !important;
}

/* Buttons */
.stButton button {
    background-color: #087F5B;
    color: #FFFFFF !important;
    border-radius: 8px;
}

/* Divider */
hr {
    border-color: #D7E5DC;
}

</style>
""", unsafe_allow_html=True)




    
# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():

    history = pd.read_csv(
        DATA_DIR / "cleaned_building_consents.csv"
    )

    comparison = pd.read_csv(
        DATA_DIR / "model_comparison.csv"
    )

    forecast = pd.read_csv(
        DATA_DIR / "future_forecast.csv"
    )

    history["Date"] = pd.to_datetime(history["Date"])
    forecast["Date"] = pd.to_datetime(forecast["Date"])

    history = history.sort_values("Date")
    forecast = forecast.sort_values("Date")

    return history, comparison, forecast


try:
    history, comparison, forecast = load_data()

except Exception as e:
    st.error(f"Unable to load project data: {e}")
    st.stop()


# ---------------- SIDEBAR ----------------

st.sidebar.title("🏗️ BuildCast NZ")
st.sidebar.caption("Construction Demand Intelligence")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Historical Trends",
        "Forecast Analysis",
        "Model Performance"
    ]
)

st.sidebar.divider()
st.sidebar.info(
    "Data Source: Stats NZ\n\n"
    "Forecasting: ARIMA, SARIMA, Prophet and Seasonal Naive"
)


# ---------------- HEADER ----------------

st.title("BuildCast NZ")
st.caption(
    "New Zealand | Residential Building Consents | "
    "Data Analytics & Forecasting"
)

st.divider()


# ---------------- OVERVIEW ----------------

# ---------------- OVERVIEW ----------------

if page == "Overview":

    st.subheader("Construction Market Overview")
    st.caption("Key insights from New Zealand residential building consents")

    # Key statistics
    latest_row = history.iloc[-1]
    peak_row = history.loc[history["Data_value"].idxmax()]

    latest_value = int(latest_row["Data_value"])
    average_value = int(history["Data_value"].mean())
    peak_value = int(peak_row["Data_value"])
    total_records = len(history)

    best_model = comparison.loc[
        comparison["MAPE"].idxmin(), "Model"
    ]

    # KPI Cards
    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Latest Monthly Consents",
        f"{latest_value:,}",
        help=f"Latest month: {latest_row['Date'].strftime('%B %Y')}"
    )

    c2.metric(
        "Average Monthly Consents",
        f"{average_value:,}"
    )

    c3.metric(
        "Peak Monthly Consents",
        f"{peak_value:,}",
        help=f"Peak month: {peak_row['Date'].strftime('%B %Y')}"
    )

    c4.metric(
        "Historical Records",
        f"{total_records:,}"
    )

    st.divider()

    st.subheader("Historical Building Consents")

    fig = px.area(
        history,
        x="Date",
        y="Data_value",
        title="New Zealand – Monthly Residential Building Consents",
        labels={
            "Date": "Year",
            "Data_value": "Number of Consents"
        }
    )

    fig.update_traces(
        line_color="#2878B5",
        fillcolor="rgba(40,120,181,0.12)"
    )

    fig.update_layout(
        template="plotly_white",
        hovermode="x unified",
        height=420
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Model Performance")

        chart = px.bar(
            comparison.sort_values("MAPE"),
            x="Model",
            y="MAPE",
            title="Forecast Error Comparison (MAPE)",
            color="MAPE",
            color_continuous_scale="Blues",
            text_auto=".2f"
        )

        chart.update_layout(
            template="plotly_white",
            height=350
        )

        st.plotly_chart(chart, use_container_width=True)

        st.info(f"Best model by MAPE: {best_model}")

    with right:
        st.subheader("Next 12 Months Forecast")

        chart = px.line(
            forecast,
            x="Date",
            y="Forecasted_Consents",
            markers=True,
            title="Forecasted Residential Building Consents"
        )

        chart.update_traces(
            line_color="#159D82",
            line_width=3
        )

        chart.update_layout(
            template="plotly_white",
            height=350
        )

        st.plotly_chart(chart, use_container_width=True)

    st.divider()

    st.subheader("Project Insight")

    st.write(
        f"""
        - Historical dataset contains **{total_records:,} monthly records**.
        - Latest recorded monthly consents: **{latest_value:,}**.
        - Highest recorded monthly consents: **{peak_value:,}** 
          in **{peak_row['Date'].strftime('%B %Y')}**.
        - **{best_model}** achieved the lowest MAPE among the evaluated models.
        """
    )

    st.caption(
        "Note: Building consents represent approvals, not completed buildings. "
        "Forecasts are estimates and should be interpreted with caution."
    )

# Historical Trends

elif page == "Historical Trends":

    st.subheader("Historical Data Analysis")

    min_date = history["Date"].min().date()
    max_date = history["Date"].max().date()

    date_range = st.date_input(
        "Select date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(date_range, tuple) and len(date_range) == 2:

        start_date, end_date = date_range

        filtered = history[
            (history["Date"].dt.date >= start_date) &
            (history["Date"].dt.date <= end_date)
        ]

        fig = px.line(
            filtered,
            x="Date",
            y="Data_value",
            title="Selected Period: Monthly Building Consents",
            labels={
                "Date": "Date",
                "Data_value": "Consents"
            }
        )

        fig.update_traces(line_color="#2878B5")
        fig.update_layout(template="plotly_white")

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Historical Data Table")
        st.dataframe(
            filtered[["Date", "Data_value"]],
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Historical Data",
            filtered.to_csv(index=False),
            file_name="historical_consents.csv",
            mime="text/csv"
        )


# ---------------- FORECAST ANALYSIS ----------------

elif page == "Forecast Analysis":

    st.subheader("12-Month Construction Forecast")

    st.info(
        "Forecast method: Seasonal Naive baseline. "
        "It repeats the previous 12-month pattern."
    )

    fig = go.Figure()

    historical_recent = history.tail(36)

    fig.add_trace(go.Scatter(
        x=historical_recent["Date"],
        y=historical_recent["Data_value"],
        mode="lines",
        name="Historical Actual",
        line=dict(color="#2878B5", width=3)
    ))

    fig.add_trace(go.Scatter(
        x=forecast["Date"],
        y=forecast["Forecasted_Consents"],
        mode="lines+markers",
        name="Future Forecast",
        line=dict(color="#159D82", width=3, dash="dash")
    ))

    fig.update_layout(
        title="Historical vs Future Building Consents",
        xaxis_title="Date",
        yaxis_title="Number of Consents",
        template="plotly_white",
        hovermode="x unified"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Forecast Values")

    st.dataframe(
        forecast,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Forecast CSV",
        forecast.to_csv(index=False),
        file_name="future_forecast.csv",
        mime="text/csv"
    )


# ---------------- MODEL PERFORMANCE ----------------

elif page == "Model Performance":

    st.subheader("Forecast Model Evaluation")

    st.caption(
        "Models evaluated on the same test period: "
        "January 2022 to September 2026."
    )

    sorted_comparison = comparison.sort_values("MAPE")

    best = sorted_comparison.iloc[0]

    a, b, c = st.columns(3)

    a.metric("Lowest MAE", f"{sorted_comparison['MAE'].min():,.2f}")
    b.metric("Lowest RMSE", f"{sorted_comparison['RMSE'].min():,.2f}")
    c.metric("Lowest MAPE", f"{sorted_comparison['MAPE'].min():.2f}%")

    st.success(
        f"Best model by MAPE: {best['Model']} "
        f"({best['MAPE']:.2f}%)"
    )

    st.subheader("Model Comparison Table")

    st.dataframe(
        sorted_comparison.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Error Metrics Comparison")

    fig = go.Figure()

    for metric in ["MAE", "RMSE", "MAPE"]:
        fig.add_trace(go.Bar(
            name=metric,
            x=comparison["Model"],
            y=comparison[metric]
        ))

    fig.update_layout(
        barmode="group",
        title="Comparison of Forecasting Models",
        template="plotly_white",
        xaxis_title="Model",
        yaxis_title="Error Value"
    )

    st.plotly_chart(fig, use_container_width=True)


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "BuildCast NZ | Data Science Portfolio Project | "
    "Source: Statistics New Zealand (Stats NZ)"
)
