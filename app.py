import streamlit as st

from model.predict import inference, model_bundle
from dashboard import render_dashboard


st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="🛍️",
    layout="wide"
)

st.sidebar.title("Customer Segmentation")

page = st.sidebar.radio(
    "Navigation",
    ["Customer Prediction", "Analytics Dashboard"]
)

if page == "Customer Prediction":

    st.title("Customer Segmentation")

    st.write(
        "Identify customer segments using Machine Learning."
    )

    with st.form("customer_form"):

        col1, col2 = st.columns(2)

        with col1:

            income = st.number_input(
                "Annual Income (k$)",
                min_value=15.0,
                max_value=137.0,
                value=90.0
            )

        with col2:

            spending_score = st.slider(
                "Spending Score",
                1, 99, 80
            )

        submitted = st.form_submit_button(
            "Predict Segment"
        )

    if submitted:

        result = inference({
            "income": income,
            "spending_score": spending_score
        })

        st.divider()

        st.subheader("Prediction Result")

        st.success(result["segment"])

        st.write("Cluster:", result["cluster"])

        summary = model_bundle["cluster_summary"].loc[
            result["cluster"]
        ]

        col1, col2 = st.columns(2)

        col1.metric(
            "Average Annual Income",
            f"${summary['Annual Income (k$)'] * 1000:,.0f}"
        )

        col2.metric(
            "Average Spending Score",
            f"{summary['Spending Score (1-100)']:.2f}"
        )

else:

    render_dashboard(model_bundle)