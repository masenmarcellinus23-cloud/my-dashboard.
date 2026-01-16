import streamlit as st
import pandas as pd
import plotly.express as px

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="My Data Dashboard", layout="wide")
st.title("📈 Interactive Data Dashboard")
st.markdown("Upload a CSV file to get started.")

# --- SIDEBAR: FILE UPLOADER ---
st.sidebar.header("1. Upload Data")
uploaded_file = st.sidebar.file_uploader("Choose a CSV file", type="csv")

# --- MAIN LOGIC ---
# This 'if' statement ensures the app only runs when a file is present
if uploaded_file is not None:
    # Load the data
    df = pd.read_csv(uploaded_file)
    
    # Show raw data preview
    st.subheader("📊 Data Preview")
    st.write(df.head())

    # --- SIDEBAR: FILTERS ---
    st.sidebar.markdown("---")
    st.sidebar.header("2. Filter Data")
    
    # Example: Filter by a numeric column (adjust 'Sales' to your column name)
    if 'Sales' in df.columns:
        min_val = float(df['Sales'].min())
        max_val = float(df['Sales'].max())
        step = (max_val - min_val) / 10 if max_val != min_val else 1.0
        
        slider_val = st.sidebar.slider("Select Sales Range", min_val, max_val, (min_val, max_val))
        df = df[(df['Sales'] >= slider_val[0]) & (df['Sales'] <= slider_val[1])]

    # --- VISUALIZATIONS ---
    st.subheader("💡 Insights")
    col1, col2 = st.columns(2)

    with col1:
        st.write("Column Distribution")
        # Automatically pick the first numeric column for a histogram
        numeric_cols = df.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            fig = px.histogram(df, x=numeric_cols[0])
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.write("Data Summary")
        st.write(df.describe())

    # --- 6. EXPORT DATA (CORRECTLY INDENTED) ---
    # These lines sit inside the 'if' block so 'df' is always defined
    st.sidebar.markdown("---")
    st.sidebar.header("3. Export Results")

    # This line was the source of the NameError fix
    csv_data = df.to_csv(index=False).encode('utf-8')

    st.sidebar.download_button(
        label="📩 Download Filtered Data",
        data=csv_data,
        file_name='my_filtered_report.csv',
        mime='text/csv',
    )

else:
    # This shows when no file is uploaded
    st.info("👋 Welcome! Please upload a CSV file using the sidebar to begin your analysis.")
    st.image("https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&q=80&w=1000")
