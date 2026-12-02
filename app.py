
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="BuildCast NZ | Construction Intelligence",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).parent

# CSV files are currently in the GitHub root folder
DATA_DIR = BASE_DIR

# =====================================================
# 2. PROFESSIONAL THEME
# =====================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #F3F6F4;
    color: #263A32;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main headings */
h1, h2, h3, h4 {
    color: #173D30 !important;
    font-weight: 700 !important;
}

/* Normal text */
.stApp p,
.stApp label,
.stApp li {
    color: #34483E;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #142820;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #D5E5DC !important;
}

/* Sidebar radio buttons */
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #FFFFFF !important;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE7DF;
    border-left: 4px solid #07865D;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 3px 12px rgba(20, 40, 32, 0.05);
}

div[data-testid="stMetricLabel"] {
    color: #52675C !important;
}

div[data-testid="stMetricValue"] {
    color: #087F5B !important;
    font-weight: 750 !important;
}

/* Chart containers */
div[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    border: 1px solid #DFE8E2;
    border-radius: 12px;
    padding: 10px;
}

/* Dataframes */
div[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border-radius: 10px;
}

/* Inputs */
.stDateInput label,
.stSelectbox label {
    color: #263A32 !important;
}

.stDateInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF;
    color: #263A32;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    background-color: #087F5B;
    color: #FFFFFF !important;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #065F46;
    color: #FFFFFF !important;
}

/* Dividers */
hr {
    border-color: #DCE7DF;
}

/* Info boxes */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. LOAD PROJECT DATA
# =====================================================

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

    # Date conversion
    history["Date"] = pd.to_datetime(history["Date"])
    forecast["Date"] = pd.to_datetime(forecast["Date"])

    # Numeric conversion
    history["Data_value"] = pd.to_numeric(
        history["Data_value"], errors="coerce"
    )

    forecast["Forecasted_Consents"] = pd.to_numeric(
        forecast["Forecasted_Consents"], errors="coerce"
    )

    comparison["MAPE"] = pd.to_numeric(
        comparison["MAPE"], errors="coerce"
    )

    comparison["MAE"] = pd.to_numeric(
        comparison["MAE"], errors="coerce"
    )

    comparison["RMSE"] = pd.to_numeric(
        comparison["RMSE"], errors="coerce"
    )

    # Clean and sort
    history = history.dropna(
        subset=["Date", "Data_value"]
    ).sort_values("Date")

    forecast = forecast.dropna(
        subset=["Date", "Forecasted_Consents"]
    ).sort_values("Date")

    comparison = comparison.dropna(
        subset=["Model"]
    )

    return history, comparison, forecast


try:
    history, comparison, forecast = load_data()

except Exception as e:
    st.error(f"Unable to load project data: {e}")
    st.info(
        "Check that all three CSV files are present in the "
        "same GitHub folder as app.py."
    )
    st.stop()


# =====================================================
# 4. CHART THEME
# =====================================================

CHART_LAYOUT = {
    "template": "plotly_white",
    "font": {
        "family": "Arial",
        "color": "#263A32",
        "size": 12
    },
    "paper_bgcolor": "#FFFFFF",
    "plot_bgcolor": "#FFFFFF",
    "margin": dict(l=30, r=25, t=65, b=35),
    "hoverlabel": {
        "bgcolor": "#142820",
        "font_color": "#FFFFFF"
    }
}


def style_chart(fig, height=400):

    fig.update_layout(
        **CHART_LAYOUT,
        height=height,
        hovermode="x unified"
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#DCE7DF",
        tickfont=dict(color="#34483E")
    )

    fig.update_yaxes(
        gridcolor="#E8EEE9",
        linecolor="#DCE7DF",
        tickfont=dict(color="#34483E")
    )

    return fig


# =====================================================
# 5. SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("# 🏗️ BuildCast NZ")

    st.caption("CONSTRUCTION DEMAND INTELLIGENCE")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Executive Overview",
            "Historical Trends",
            "Forecast Intelligence",
            "Model Performance",
            "About Project"
        ]
    )

    st.divider()

    st.markdown("### DATA INFORMATION")

    st.write("🇳🇿 New Zealand")

    st.write("🏢 Residential Buildings")

    st.write("📅 Monthly Historical Data")

    st.write("📊 Stats NZ")

    st.divider()

    st.caption("Data Science Portfolio Project")


# =====================================================
# 6. MAIN HEADER
# =====================================================

st.markdown(
    "<h1>🏗️ BuildCast NZ</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "Construction Market Analytics & Demand Forecasting"
)

st.caption(
    "New Zealand | Residential Building Consents | "
    "Historical Analysis & Predictive Modelling"
)

st.divider()


# =====================================================
# 7. EXECUTIVE OVERVIEW
# =====================================================

if page == "Executive Overview":

    st.subheader("Executive Market Overview")

    st.write(
        "Explore historical residential building consent activity "
        "and understand the expected direction of future demand."
    )

    latest_row = history.iloc[-1]

    peak_row = history.loc[
        history["Data_value"].idxmax()
    ]

    latest_value = int(latest_row["Data_value"])

    average_value = int(
        history["Data_value"].mean()
    )

    peak_value = int(
        peak_row["Data_value"]
    )

    best_model = comparison.loc[
        comparison["MAPE"].idxmin(), "Model"
    ]

    # KPI CARDS
    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Latest Monthly Consents",
        f"{latest_value:,}",
        help=latest_row["Date"].strftime("%B %Y")
    )

    c2.metric(
        "Average Monthly Consents",
        f"{average_value:,}"
    )

    c3.metric(
        "Peak Monthly Consents",
        f"{peak_value:,}",
        help=peak_row["Date"].strftime("%B %Y")
    )

    c4.metric(
        "Historical Records",
        f"{len(history):,}"
    )

    st.divider()

    # HISTORICAL CHART
    st.subheader("Long-Term Construction Activity")

    fig = px.area(
        history,
        x="Date",
        y="Data_value",
        labels={
            "Date": "Year",
            "Data_value": "Building Consents"
        }
    )

    fig.update_traces(
        line_color="#07865D",
        fillcolor="rgba(7,134,93,0.15)"
    )

    style_chart(fig, 420)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # TWO COLUMN SECTION
    left, right = st.columns(2)

    with left:

        st.subheader("Forecast Model Comparison")

        model_chart = px.bar(
            comparison.sort_values("MAPE"),
            x="Model",
            y="MAPE",
            color="Model",
            text_auto=".2f",
            labels={
                "MAPE": "MAPE (%)",
                "Model": "Forecast Model"
            }
        )

        model_chart.update_traces(
            marker_color="#07865D"
        )

        style_chart(model_chart, 350)

        st.plotly_chart(
            model_chart,
            use_container_width=True
        )

    with right:

        st.subheader("Next 12 Months Forecast")

        forecast_chart = px.line(
            forecast,
            x="Date",
            y="Forecasted_Consents",
            markers=True,
            labels={
                "Date": "Forecast Month",
                "Forecasted_Consents": "Forecasted Consents"
            }
        )

        forecast_chart.update_traces(
            line_color="#D49A32",
            line_width=3,
            marker_size=8
        )

        style_chart(forecast_chart, 350)

        st.plotly_chart(
            forecast_chart,
            use_container_width=True
        )

    st.divider()

    st.subheader("Key Business Insights")

    i1, i2, i3 = st.columns(3)

    with i1:
        st.markdown("### 📈 Historical Activity")
        st.write(
            f"The dataset contains {len(history):,} monthly "
            "observations of residential building consents."
        )

    with i2:
        st.markdown("### 🎯 Best Evaluated Model")
        st.write(
            f"{best_model} achieved the lowest MAPE "
            "among the evaluated forecasting models."
        )

    with i3:
        st.markdown("### 🔮 Forecast Horizon")
        st.write(
            "The project generates estimates for the "
            "next 12 months."
        )

    st.info(
        "Important: Building consents represent approvals, "
        "not the number of buildings actually completed. "
        "Forecasts are estimates and are subject to uncertainty."
    )


# =====================================================
# 8. HISTORICAL TRENDS
# =====================================================

elif page == "Historical Trends":

    st.subheader("Historical Market Analysis")

    st.write(
        "Explore monthly building consent activity "
        "across the available historical period."
    )

    min_date = history["Date"].min().date()
    max_date = history["Date"].max().date()

    col1, col2 = st.columns(2)

    with col1:

        start_date = st.date_input(
            "Start Date",
            value=min_date,
            min_value=min_date,
            max_value=max_date
        )

    with col2:

        end_date = st.date_input(
            "End Date",
            value=max_date,
            min_value=min_date,
            max_value=max_date
        )

    if start_date > end_date:

        st.warning("Start date cannot be after end date.")

    else:

        filtered = history[
            (history["Date"].dt.date >= start_date) &
            (history["Date"].dt.date <= end_date)
        ].copy()

        if filtered.empty:

            st.warning("No records available for this date range.")

        else:

            # PERIOD METRICS
            a, b, c = st.columns(3)

            a.metric(
                "Selected Period Records",
                f"{len(filtered):,}"
            )

            b.metric(
                "Average Monthly Consents",
                f"{filtered['Data_value'].mean():,.0f}"
            )

            c.metric(
                "Maximum Consents",
                f"{filtered['Data_value'].max():,.0f}"
            )

            st.divider()

            # TREND CHART
            st.subheader("Monthly Consent Trend")

            fig = px.line(
                filtered,
                x="Date",
                y="Data_value",
                labels={
                    "Date": "Date",
                    "Data_value": "Number of Consents"
                }
            )

            fig.update_traces(
                line_color="#07865D",
                line_width=2
            )

            style_chart(fig, 430)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            # YEARLY ANALYSIS
            filtered["Year"] = filtered["Date"].dt.year

            yearly = (
                filtered.groupby("Year")["Data_value"]
                .sum()
                .reset_index()
            )

            st.subheader("Yearly Building Consent Volume")

            yearly_chart = px.bar(
                yearly,
                x="Year",
                y="Data_value",
                labels={
                    "Year": "Year",
                    "Data_value": "Total Consents"
                },
                text_auto=".3s"
            )

            yearly_chart.update_traces(
                marker_color="#087F8C"
            )

            style_chart(yearly_chart, 380)

            st.plotly_chart(
                yearly_chart,
                use_container_width=True
            )

            st.divider()

            st.subheader("Historical Data Table")

            display_data = filtered[
                ["Date", "Data_value"]
            ].copy()

            display_data["Date"] = (
                display_data["Date"].dt.strftime("%B %Y")
            )

            display_data.columns = [
                "Month",
                "Building Consents"
            ]

            st.dataframe(
                display_data.sort_values(
                    "Month",
                    ascending=False
                ),
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Historical Data",
                filtered.to_csv(index=False),
                file_name="historical_building_consents.csv",
                mime="text/csv"
            )


# =====================================================
# 9. FORECAST INTELLIGENCE
# =====================================================

elif page == "Forecast Intelligence":

    st.subheader("Future Construction Demand Forecast")

    st.write(
        "Explore the next 12 months of forecasted "
        "New Zealand residential building consents."
    )

    total_forecast = forecast[
        "Forecasted_Consents"
    ].sum()

    avg_forecast = forecast[
        "Forecasted_Consents"
    ].mean()

    highest_forecast = forecast[
        "Forecasted_Consents"
    ].max()

    f1, f2, f3 = st.columns(3)

    f1.metric(
        "Forecast Period",
        f"{len(forecast)} Months"
    )

    f2.metric(
        "Average Monthly Forecast",
        f"{avg_forecast:,.0f}"
    )

    f3.metric(
        "Highest Forecast",
        f"{highest_forecast:,.0f}"
    )

    st.divider()

    st.subheader("12-Month Forecast Trend")

    fig = px.line(
        forecast,
        x="Date",
        y="Forecasted_Consents",
        markers=True,
        labels={
            "Date": "Forecast Month",
            "Forecasted_Consents": "Predicted Consents"
        }
    )

    fig.update_traces(
        line_color="#07865D",
        line_width=3,
        marker_size=9
    )

    style_chart(fig, 450)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    st.subheader("Forecast Results")

    forecast_table = forecast.copy()

    forecast_table["Date"] = (
        forecast_table["Date"].dt.strftime("%B %Y")
    )

    forecast_table.columns = [
        "Forecast Month",
        "Forecasted Building Consents"
    ]

    st.dataframe(
        forecast_table,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Forecast Results",
        forecast.to_csv(index=False),
        file_name="future_building_consents_forecast.csv",
        mime="text/csv"
    )

    st.info(
        "The forecast uses the Seasonal Naive baseline model, "
        "which repeats the latest 12-month seasonal pattern. "
        "Actual future values may differ."
    )


# =====================================================
# 10. MODEL PERFORMANCE
# =====================================================

elif page == "Model Performance":

    st.subheader("Forecast Model Evaluation")

    st.write(
        "Four forecasting approaches were evaluated "
        "using the same test period: January 2022 to September 2026."
    )

    best_mape_row = comparison.loc[
        comparison["MAPE"].idxmin()
    ]

    best_mae_row = comparison.loc[
        comparison["MAE"].idxmin()
    ]

    best_rmse_row = comparison.loc[
        comparison["RMSE"].idxmin()
    ]

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Lowest MAE",
        f"{best_mae_row['MAE']:.2f}",
        help=str(best_mae_row["Model"])
    )

    m2.metric(
        "Lowest RMSE",
        f"{best_rmse_row['RMSE']:.2f}",
        help=str(best_rmse_row["Model"])
    )

    m3.metric(
        "Lowest MAPE",
        f"{best_mape_row['MAPE']:.2f}%",
        help=str(best_mape_row["Model"])
    )

    st.success(
        f"Best model by MAPE: {best_mape_row['Model']} "
        f"({best_mape_row['MAPE']:.2f}%)"
    )

    st.divider()

    # MAE CHART
    st.subheader("Mean Absolute Error (MAE)")

    mae_chart = px.bar(
        comparison.sort_values("MAE"),
        x="Model",
        y="MAE",
        color="Model",
        text_auto=".2f"
    )

    mae_chart.update_traces(
        marker_color="#07865D"
    )

    style_chart(mae_chart, 350)

    st.plotly_chart(
        mae_chart,
        use_container_width=True
    )

    # RMSE CHART
    st.subheader("Root Mean Squared Error (RMSE)")

    rmse_chart = px.bar(
        comparison.sort_values("RMSE"),
        x="Model",
        y="RMSE",
        color="Model",
        text_auto=".2f"
    )

    rmse_chart.update_traces(
        marker_color="#087F8C"
    )

    style_chart(rmse_chart, 350)

    st.plotly_chart(
        rmse_chart,
        use_container_width=True
    )

    # MAPE CHART
    st.subheader("Mean Absolute Percentage Error (MAPE)")

    mape_chart = px.bar(
        comparison.sort_values("MAPE"),
        x="Model",
        y="MAPE",
        color="Model",
        text_auto=".2f"
    )

    mape_chart.update_traces(
        marker_color="#D49A32"
    )

    style_chart(mape_chart, 350)

    st.plotly_chart(
        mape_chart,
        use_container_width=True
    )

    st.divider()

    st.subheader("Complete Model Comparison")

    st.dataframe(
        comparison.round(3),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Lower MAE, RMSE and MAPE values indicate lower "
        "forecasting error. Model performance may vary "
        "with different time periods."
    )


# =====================================================
# 11. ABOUT PROJECT
# =====================================================

elif page == "About Project":

    st.subheader("About BuildCast NZ")

    st.write(
        """
        BuildCast NZ is a Data Science and Time Series Forecasting
        project focused on analysing New Zealand residential
        building consent activity and estimating future demand.
        """
    )

    st.divider()

    st.subheader("Project Objectives")

    st.markdown("""
    - Analyse historical residential building consent trends.
    - Understand long-term changes in construction activity.
    - Compare statistical forecasting models.
    - Generate a 12-month future forecast.
    - Present insights through an interactive dashboard.
    """)

    st.subheader("Dataset Information")

    st.write(
        "Source: Statistics New Zealand (Stats NZ)"
    )

    st.write(
        f"Historical observations: {len(history):,}"
    )

    st.write(
        f"Historical period: "
        f"{history['Date'].min().strftime('%B %Y')} "
        f"to {history['Date'].max().strftime('%B %Y')}"
    )

    st.divider()

    st.subheader("Forecasting Methodology")

    st.markdown("""
    **Models evaluated:**

    1. ARIMA – Autoregressive Integrated Moving Average
    2. SARIMA – Seasonal ARIMA
    3. Prophet – Time series forecasting model
    4. Seasonal Naive – Seasonal baseline forecasting

    **Evaluation metrics:**

    - MAE – Mean Absolute Error
    - RMSE – Root Mean Squared Error
    - MAPE – Mean Absolute Percentage Error
    """)

    st.divider()

    st.subheader("Project Limitations")

    st.markdown("""
    - The forecast is based on historical patterns.
    - The evaluation period may not represent every future market condition.
    - Building consents represent approvals, not completed construction.
    - The current analysis focuses on the national residential series.
    - Forecast results should be treated as estimates, not guarantees.
    """)

    st.divider()

    st.subheader("Data Source")

    st.markdown(
        "[Statistics New Zealand – CSV Files for Download]"
        "(https://www.stats.govt.nz/large-datasets/csv-files-for-download/)"
    )


# =====================================================
# 12. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:15px;
        color:#52675C;
        font-size:13px;
    ">
    <b style="color:#173D30;">BUILDCAST NZ</b><br>
    Construction Demand Intelligence |
    Data Science Portfolio Project<br>
    Data Source: Statistics New Zealand (Stats NZ)
    </div>
    """,
    unsafe_allow_html=True
)
