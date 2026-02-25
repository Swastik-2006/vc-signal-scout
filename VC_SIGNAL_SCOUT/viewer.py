import streamlit as st
import pandas as pd

st.set_page_config(page_title="VC Signal Scout", layout="wide")

st.title("🚀 VC Signal Scout")

# Load CSV
df = pd.read_csv("signals.csv")

# Sidebar filters
st.sidebar.header("Filters")

search_term = st.sidebar.text_input("Search by entity name")

source_filter = st.sidebar.selectbox(
    "Filter by Source",
    ["All"] + sorted(df["source_name"].unique())
)

confidence_filter = st.sidebar.slider(
    "Minimum Confidence",
    0.0, 1.0, 0.7
)

filtered_df = df.copy()

# Apply filters
if search_term:
    filtered_df = filtered_df[
        filtered_df["entity_name"].str.contains(search_term, case=False, na=False)
    ]

if source_filter != "All":
    filtered_df = filtered_df[
        filtered_df["source_name"] == source_filter
    ]

filtered_df = filtered_df[
    filtered_df["confidence"] >= confidence_filter
]

st.write(f"Showing {len(filtered_df)} signals")
st.dataframe(filtered_df, use_container_width=True)

# Export option
st.download_button(
    label="Download Filtered CSV",
    data=filtered_df.to_csv(index=False),
    file_name="filtered_signals.csv",
    mime="text/csv"
)