import streamlit as st
import pandas as pd

import matplotlib.pyplot as plt
def render_dashboard(bundle):

    st.header("Customer Analytics Dashboard")

    counts = pd.Series(bundle["segment_counts"])

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Customers", int(counts.sum()))
    col2.metric("Customer Segments", len(counts))
    col3.metric("Silhouette Score", "0.5547")

    st.divider()

    st.subheader("Customer Segment Distribution")

    counts = counts.sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(10, 4))

    bars = ax.barh(
        counts.index,
        counts.values,
        color="#0F766E"
    )

    ax.bar_label(bars, padding=4)
    ax.invert_yaxis()
    ax.set_xlim(0, counts.max() * 1.15)
    ax.set_xlabel("Number of Customers")

    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.subheader("Segment Characteristics")

    summary = bundle["cluster_summary"].copy()

    summary["Segment"] = summary.index.map(
        bundle["segment_names"]
    )

    st.dataframe(summary.round(2))

    st.subheader("Model Performance Comparison")

    st.dataframe(
        bundle["metrics"],
        hide_index=True
    )

    st.success(
        "Selected Model: K-Means Clustering"
    )