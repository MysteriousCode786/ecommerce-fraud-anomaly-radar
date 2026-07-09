import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- DASHBOARD CONFIGURATION ---
st.set_page_config(
    page_title = 'E-Commerce Anomaly Detection Radar',
    page_icon = "🚨",
    layout = "wide",
    initial_sidebar_state = "expanded"
)

# --- CACHED DATA LOADING FUNCTION (OPTIMIZED FOR PERFORMANCE) ---
@st.cache_data
def load_data():
    # Load dataset and parse datetime structures
    df = pd.read_csv('ecommerce_anomaly_data.csv')
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    df['Delivery_Date'] = pd.to_datetime(df['Delivery_Date'])
    return df

df = load_data()

# --- SIDEBAR INTERACTIVE FILTERS ---
st.sidebar.header("🎯 System Control Panel")
st.sidebar.markdown("Filter and isolate transaction telemetry in real-time.")

# Category Filter Multi-Select
categories = df['Product_Category'].unique().tolist()
selected_categories = st.sidebar.multiselect(
    "Select Product Categories",
    options = categories,
    default = categories
)

# Anomaly View Toggle 
view_mode = st.sidebar.radio(
    "Data View Mode",
    options = ['All Transactions', 'Anomalies Only', 'Clean transactions Only']
)

# --- FILTERING LOGIC APPLICATION ---
filtered_df = df[df['Product_Category'].isin(selected_categories)]

if view_mode == "Anomalies Only":
    filtered_df = filtered_df[filtered_df['Is_Anomaly'] == 1]
elif view_mode == "Clean transactions Only":
    filtered_df = filtered_df[filtered_df['Is_Anomaly'] == 0]

# --- MAIN DASHBOARD HEADER ---
st.title("🚨 E-Commerce Fraud & Anomaly Detection Radar")
st.markdown("An advanced hybrid ML system monitoring operational risk, system glitches, and pricing manipulation.")
st.markdown("---")

# --- EXECUTIVE KPI METRICS LAYER ---
total_orders = len(filtered_df)
total_revenue = filtered_df['Total_Amount'].sum()
anomaly_count = filtered_df['Is_Anomaly'].sum()
anomaly_rate = (anomaly_count / total_orders * 100) if total_orders > 0 else 0

# Displaying operational telemetry columns
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label = "📦 Total Evaluated Orders", value = f"{total_orders:,}")

with col2:
    st.metric(label = "💰 Total Transaction value", value = f"{total_revenue:,.2f}")

with col3:
    st.metric(label = "🛑 Detected Anomalies", value = f"{anomaly_count}", delta = f"{anomaly_count} Flags", delta_color = "inverse")

with col4:
    st.metric(label = "📉 Operational Anomaly rate", value = f"{anomaly_rate:.2f}%")

st.markdown("---")

# --- INTERACTIVE VISUALIZATIONS ---
st.subheader("📊 Operational Risk Analytics & Visualizations")

# Creating layout splits for side-by-side graphs
graph_col1, graph_col2 = st.columns(2)

with graph_col1:
    st.markdown('### 🕒 Anomaly Trend Over Time')
    # Group data by date to analyze the daily count of anomalies
    timeline_df = filtered_df.groupby(filtered_df['Order_Date'].dt.date)['Is_Anomaly'].sum().reset_index()
    timeline_df.columns = ['Date', 'Anomaly Count']

    # Generative interactive line plot using Plotly Express
    fig_line = px.line(
        timeline_df,
        x = 'Date',
        y = 'Anomaly Count',
        title = "Daily Anomaly Outbreak Timeline",
        labels = {'Anomaly Count': 'Flags Detected'},
        color_discrete_sequence = ['#FF4B4B']
    )
    fig_line.update_layout(hovermode = "x unified", template = "plotly_white")
    st.plotly_chart(fig_line, use_container_width = True)

with graph_col2:
    st.markdown('#### 🏷️ Risk Level by Product Category')
    # Calculate anomaly volumes per category
    category_risk = filtered_df.groupby('Product_Category')['Is_Anomaly'].sum().reset_index()
    category_risk.columns = ['Product Category', 'Total Anomalies']
    category_risk = category_risk.sort_values(by = 'Total Anomalies', ascending = False)

    # Generative interactive bar plot
    fig_bar = px.bar(
        category_risk,
        x = 'Product Category',
        y = 'Total Anomalies',
        title = 'Anomaly Density Heatmap',
        color = 'Total Anomalies',
        color_continuous_scale = 'Reds'
    )
    fig_bar.update_layout(template = "plotly_white")
    st.plotly_chart(fig_bar, use_container_width = True)

# --- FINAL TRANSACTION DATA INSPECTOR TABLE ---
st.markdown("---")
st.subheader("🔍 Real-Time Transaction Security Audit Table")
st.markdown("Below is the filtered telemetry database. High-risk logs can be isolated and reviewed instantly.")

# Highlight anomalies rows with a subtle light-red color formatting for security teams
def highlight_anomalies(row):
    return['background-color: #FFD2D2; color: #000000;' if row ['Is_Anomaly'] == 1 else '' for _ in row]

# Displaying interactive data frame with custom coloring rules
st.dataframe(
    filtered_df.style.apply(highlight_anomalies, axis = 1),
    use_container_width = True
)
