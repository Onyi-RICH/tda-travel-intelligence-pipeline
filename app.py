
# User Interface
# Use the Automated Path
# Since i do not need to download the CSV manually, Streamlit web dashboard can read from kagglehub automatically. 

import streamlit as st
import kagglehub
import os
import plotly.express as px
from pipeline_steps import (
    step_1_ingestion_layer,
    step_2_volatility_mapping,
    step_3_transformation_and_anomaly_detection
)

# 1. PAGE CONFIGURATION & THEME
st.set_page_config(
    page_title="TDA Travel Intelligence Platform", 
    page_icon="✈️",
    layout="wide"
)

# Custom styling to mimic TDA's corporate reporting colors (Navy, Blue, White)
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    h1, h2, h3 { color: #0f2c59; }
    </style>
""", unsafe_allow_html=True)

st.title("✈️ Travel Data + Analytics (TDA) Ingestion Dashboard")
st.markdown("### Automated Retail Channel Distribution Ingestion & Volatility Mapping Engine")

# 2. AUTOMATED CACHED DATA INGESTION LAYER (Resolves manual download issue using kagglehub setup)
@st.cache_data(show_spinner=False)
def load_and_clean_data():
    # Downloads or fetches from local cache automatically
    download_path = kagglehub.dataset_download("jessemostipak/hotel-booking-demand")
    csv_file_path = os.path.join(download_path, "hotel_bookings.csv")
    
    # Run the modular pipeline transformations
    raw_data = step_1_ingestion_layer(csv_file_path)
    healed_data = step_2_volatility_mapping(raw_data)
    return healed_data

# Execute back-end extraction smoothly
try:
    with st.spinner("🔄 Activating TDA Data Ingestion Pipelines via Kaggle Hub API..."):
        healed_data = load_and_clean_data()


    # 3. CONTROL PANEL SIDEBAR (To shift between Peace and Shock booking periods)
    st.sidebar.image("https://icons8.com", width=80)
    st.sidebar.header("TDA Analytics Control Room")
    st.sidebar.markdown("Use these controls to switch historical analysis windows.")
    
    available_years = sorted(healed_data['booking_date'].dt.year.unique())
    selected_year = st.sidebar.selectbox("Select Booking Year Window", available_years, index=1) # Defaults to 2016
    selected_month = st.sidebar.slider("Select Target Booking Month", min_value=1, max_value=12, value=11) # Defaults to Nov (Shock window)
    
    # 4. RUN DYNAMIC TRANSFORMATION & ANOMALY DETECTOR (Process selected window dynamically)
    transformed_data, anomalies = step_3_transformation_and_anomaly_detection(
        healed_data, selected_month, selected_year
    )
    
    st.markdown("---")

    # 5. DYNAMIC ALARM WARNING TRIGGER UI (Addresses: The Anomaly Injection Problem)
    if anomalies is not None:
        for region, row in anomalies.iterrows():
            # If cancellation ratio breaks the 35% threshold, flag a critical market shock banner
            if row['cancel_ratio'] > 0.35:
                st.error(f"🚨 **CRITICAL MARKET ANOMALY WARNING:** Destination corridor **[{region}]** has generated an unsustainable cancellation rate of **{row['cancel_ratio']:.1%}** during this booking window. Urgent risk of systemic network inventory and revenue asset deflation.")

    
    # 6. EXECUTING VISUAL KPI METRICS CARDS LAYER
    col1, col2, col3 = st.columns(3)
    
    with col1:
        total_net = transformed_data['net_revenue'].sum() if not transformed_data.empty else 0
        st.metric(
            label="Net Market Revenue Yield (Gross - Cancellations)", 
            value=f"€{total_net:,.2f}",
            delta="Stabilized Volume" if total_net > 0 else "Net Structural Deficit"
        )
    with col2:
        total_pax = transformed_data['pax_count'].sum() if not transformed_data.empty else 0
        st.metric(
            label="Active Passenger Demand (Pax)", 
            value=f"{int(total_pax):,}"
        )
    with col3:
        avg_price = transformed_data['price_per_pax'].mean() if not transformed_data.empty else 0
        st.metric(
            label="Average Ticket Valuation (Inflation Control)", 
            value=f"€{avg_price:.2f}",
            delta="Isolating Rate Anomalies"
        )

    st.markdown("---")

    
    
    # 7. METRICS VISUALIZATION LAYOUT (Replicating TDA Report Layouts)
    col_chart1, col_chart2 = st.columns([2, 3])
    
    with col_chart1:
        st.subheader("📊 Sales Share of New Bookings by Season")
        st.markdown("*Replicating left-side pie chart metrics from TDA's market bulletins.*")
        if not transformed_data.empty:
            # Recreate the exact structural season distribution breakdown
            fig_pie = px.pie(
                transformed_data, 
                values='gross_revenue', 
                names='tda_season', 
                hole=0.4,
                color_discrete_sequence=['#0f2c59', '#3f72af', '#dbe2ef']
            )
            fig_pie.update_layout(margin=dict(t=10, b=10, l=10, r=10))
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.info("ℹ️ No transactional booking history logged for this selected time matrix.")
            
    with col_chart2:
        st.subheader("📈 Regional Distribution & Quality Performance Index")
        st.markdown("*Addresses: The Volatility Mapping Problem by tracking cancellation velocity metrics.*")
        if anomalies is not None:
            # Clean data formatting inside Streamlit's structural data table
            formatted_anomalies = anomalies.reset_index().rename(columns={
                'tda_region': 'Geographic Corridor',
                'total_bookings': 'Gross Bookings Received',
                'total_cancellations': 'Cancellations Count',
                'net_revenue_yield': 'Net Financial Yield',
                'cancel_ratio': 'Cancellation Rate'
            })
            
            st.dataframe(
                formatted_anomalies.style.format({
                    'Net Financial Yield': '€{:,.2f}',
                    'Cancellation Rate': '{:.1%}'
                }), 
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("ℹ️ Regional database tables are empty for this selected filter block.")

except Exception as e:
    st.error(f"🚫 Critical Framework Error: Ingestion pipeline execution terminated unexpectedly. Root cause: {str(e)}")
