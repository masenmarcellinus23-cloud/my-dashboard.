import streamlit as st
import pandas as pd

st.set_page_config(page_title="Data Pro Dashboard", layout="wide")
st.title("📊 My Professional Dashboard")

# 1. SIDEBAR - FILE UPLOADER
st.sidebar.header("1. Upload Your Data")
uploaded_file = st.sidebar.file_uploader("Choose a CSV file", type="csv")

# We only run the dashboard if a file is actually uploaded
if uploaded_file is not None:
    # 2. DEFINE 'df' (This fixes your error!)
    df = pd.read_csv(uploaded_file)
    
    # 3. DYNAMIC FILTERS
    st.sidebar.header("2. Data Filters")
    numeric_columns = df.select_dtypes(include=['number']).columns.tolist()

    if numeric_columns:
        filter_col = st.sidebar.selectbox("Filter by column:", numeric_columns)
        min_val = float(df[filter_col].min())
        max_val = float(df[filter_col].max())
        
        threshold = st.sidebar.slider(f"Show {filter_col} >=:", min_val, max_val, min_val)
        
        # We update the 'df' variable here
        df = df[df[filter_col] >= threshold]

    # 4. SUMMARY METRICS
    st.subheader("Quick Stats")
    if numeric_columns:
        c1, c2 = st.columns(2)
        c1.metric(f"Total {filter_col}", f"{df[filter_col].sum():,.0f}")
        c2.metric(f"Average", f"{df[filter_col].mean():,.2f}")

    # 5. DATA VISUALS
    st.subheader("Data Table")
    st.dataframe(df, use_container_width=True)

    # Simple chart logic to avoid the 'KeyError' you had earlier
    if len(df.columns) >= 2:
        st.subheader("Visual Analysis")
        cols = df.columns.tolist()
        x = st.selectbox("X-axis:", cols, index=0)
        # Prevent picking same column for Y to avoid error
        y_options = [c for c in cols if c != x]
        if y_options:
            y = st.selectbox("Y-axis:", y_options, index=0)
            st.line_chart(df.set_index(x)[y])

else:
    # This shows when the dashboard is empty
    st.info("👋 Welcome! Please upload a CSV file in the sidebar to start.")
    st.write("Example CSV format: Name, Sales, Date")
    # --- 6. EXPORT DATA ---
st.sidebar.markdown("---") # Adds a visual divider line
st.sidebar.header("3. Export Results")

# Convert the current (filtered) dataframe to a CSV string
csv_data = df.to_csv(index=False).encode('utf-8')

st.sidebar.download_button(
    label="📩 Download Filtered Data",
    data=csv_data,
    file_name='my_filtered_report.csv',
    mime='text/csv',
)

st.sidebar.info("This will download only the rows currently visible in your table.")