
import streamlit as st
import pandas as pd
import plotly.express as px

from invoice_processor import extract_invoice_details
from expense_analyzer import analyze_expenses


# Page configuration
st.set_page_config(
    page_title="AI Invoice & Expense Analyzer",
    page_icon="📊",
    layout="wide"
)


# Custom dashboard heading
st.title("📊 AI Invoice & Expense Analyzer")

st.write(
    "Upload PDF invoices, extract important details "
    "and analyze business expenses."
)

st.divider()


# Invoice upload
st.subheader("📂 Upload Invoices")

uploaded_files = st.file_uploader(
    "Upload one or more PDF invoices",
    type=["pdf"],
    accept_multiple_files=True
)


if uploaded_files:

    invoices = []

    # Process uploaded invoices
    with st.spinner("Processing invoices..."):

        for file in uploaded_files:

            try:
                details = extract_invoice_details(file)
                invoices.append(details)

            except Exception as error:
                st.error(
                    f"Could not process {file.name}: {error}"
                )

    if invoices:

        # Analyze expenses
        df, total_expense = analyze_expenses(invoices)

        # Dashboard metrics
        st.divider()
        st.header("📈 Expense Overview")

        col1, col2 = st.columns(2)

        col1.metric(
            "Invoices Processed",
            len(invoices)
        )

        col2.metric(
            "Total Expenses",
            f"${total_expense:,.2f}"
        )

        # Invoice details
        st.divider()
        st.subheader("📋 Extracted Invoice Details")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        # Expense chart
        valid_df = df.dropna(subset=["total_amount"])

        if not valid_df.empty:

            st.divider()
            st.subheader("📊 Invoice-wise Expense Analysis")

            chart = px.bar(
                valid_df,
                x="invoice_number",
                y="total_amount",
                color="vendor",
                title="Expenses by Invoice",
                labels={
                    "invoice_number": "Invoice Number",
                    "total_amount": "Amount",
                    "vendor": "Vendor"
                },
                text_auto=".2f"
            )

            st.plotly_chart(
                chart,
                use_container_width=True
            )

        else:
            st.warning(
                "No valid invoice amounts were extracted."
            )

        # Download CSV report
        st.divider()
        st.subheader("📥 Download Report")

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Expense Report (CSV)",
            data=csv,
            file_name="invoice_expense_report.csv",
            mime="text/csv"
        )

else:

    st.info(
        "Please upload a PDF invoice to get started."
    )


# Footer
st.divider()

st.caption(
    "AI Invoice & Expense Analyzer | Built with Python, "
    "Streamlit, Pandas and Plotly"
)
