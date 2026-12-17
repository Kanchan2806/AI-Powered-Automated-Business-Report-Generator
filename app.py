
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import tempfile
from ai_engine import generate_ai_response
from rag_engine import process_pdf, search_document


st.set_page_config(
    page_title="AI Business Report Generator",
    page_icon="📊",
    layout="wide"
)

# Professional Blue Theme
st.markdown("""
<style>
/* Fix White Text on White Background */

.stApp,
.stApp p,
.stApp label,
.stApp span,
.stApp div,
.stApp li,
.stApp small {
    color: #123B68;
}

/* Input Fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
.stSelectbox div {
    color: #123B68 !important;
}

/* Headings */
h1, h2, h3, h4 {
    color: #123B68 !important;
}

/* Sidebar Text */
[data-testid="stSidebar"] * {
    color: white !important;
}

/* Main Background */
.stApp {
    background-color: #F4F7FC;
}

/* Main Heading */
h1 {
    color: #123B68 !important;
    font-weight: 700;
}

h2, h3 {
    color: #1D4E89 !important;
    font-weight: 600;
}

p, label, span {
    color: #123B68;
}

/* Sub Headings */
h2, h3 {
    color: #1D4E89;
    font-weight: 600;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #123B68;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* Buttons */
.stButton > button {
    background-color: #1D70B8;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #123B68;
    color: white;
    border: 1px solid #FFFFFF;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #D8E5F5;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(18, 59, 104, 0.08);
}

/* Data Table */
[data-testid="stDataFrame"] {
    border: 1px solid #D8E5F5;
    border-radius: 10px;
}

/* File Uploader */
[data-testid="stFileUploader"] {
    background-color: white;
    border: 1px dashed #1D70B8;
    border-radius: 10px;
    padding: 12px;
}

</style>
""", unsafe_allow_html=True)

st.title("📊 AI-Powered Automated Business Report Generator")

st.write(
    "Upload your business dataset and generate "
    "automatic business reports."
)

st.divider()


st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select Page",
    [
        "Home",
        "Upload Data",
        "Data Preview",
        "Business Analysis",
        "Data Visualization",
        "AI Insights",
        "Document Q&A",
        "Download Report"
    ]
)

if menu == "Home":

    st.header("Welcome to Business Report Generator")

    st.write(
        "This application helps businesses analyze "
        "their data and generate reports automatically."
    )

    st.info(
        "Upload your Excel or CSV file to start "
        "business analysis."
    )

    st.subheader("Project Features")

    col1, col2, col3 = st.columns(3)

    col1.metric("Features", "7")
    col2.metric("File Types", "2")
    col3.metric("Analysis", "Automatic")

# ---------------------------------
# 5. UPLOAD DATA
# ---------------------------------

elif menu == "Upload Data":

    st.header("Upload Business Dataset")

    uploaded_file = st.file_uploader(
        "Choose Excel or CSV File",
        type=["csv", "xlsx"]
    )

    if uploaded_file is not None:

        try:

            if uploaded_file.name.endswith(".csv"):
                df = pd.read_csv(uploaded_file)

            else:
                df = pd.read_excel(uploaded_file)

            st.session_state["business_data"] = df

            st.success("File Uploaded Successfully!")

            st.write("Total Rows:", df.shape[0])
            st.write("Total Columns:", df.shape[1])

            st.subheader("Uploaded Data")
            st.dataframe(df, use_container_width=True)

        except Exception as e:

            st.error(f"File Error: {e}")

# ---------------------------------
# 6. DATA PREVIEW
# ---------------------------------

elif menu == "Data Preview":

    st.header("Dataset Preview")

    if "business_data" in st.session_state:

        df = st.session_state["business_data"]

        st.dataframe(df, use_container_width=True)

        st.subheader("Dataset Information")

        st.write("Rows:", df.shape[0])
        st.write("Columns:", df.shape[1])

        st.subheader("Column Names")

        st.write(list(df.columns))

        st.subheader("Missing Values")

        st.write(df.isnull().sum())

    else:

        st.warning("Please upload a dataset first.")


# 7. BUSINESS ANALYSIS


elif menu == "Business Analysis":

    st.header("Business Data Analysis")

    if "business_data" in st.session_state:

        df = st.session_state["business_data"]

        df.columns = df.columns.str.strip()

        sales_columns = [
            c for c in df.columns
            if c.lower() == "sales"
        ]

        profit_columns = [
            c for c in df.columns
            if c.lower() == "profit"
        ]

        if sales_columns and profit_columns:

            sales_col = sales_columns[0]
            profit_col = profit_columns[0]

            sales = pd.to_numeric(
                df[sales_col], errors="coerce"
            )

            profit = pd.to_numeric(
                df[profit_col], errors="coerce"
            )

            total_sales = sales.sum()
            total_profit = profit.sum()
            total_orders = len(df)
            average_sales = sales.mean()

            col1, col2 = st.columns(2)

            col1.metric(
                "Total Sales",
                f"₹{total_sales:,.2f}"
            )

            col2.metric(
                "Total Profit",
                f"₹{total_profit:,.2f}"
            )

            col3, col4 = st.columns(2)

            col3.metric(
                "Total Orders",
                total_orders
            )

            col4.metric(
                "Average Sales",
                f"₹{average_sales:,.2f}"
            )

            st.success("Analysis Completed!")

        else:

            st.warning(
                "Dataset must contain Sales and Profit columns."
            )

    else:

        st.warning("Please upload a dataset first.")

# ---------------------------------
# 8. DATA VISUALIZATION
# ---------------------------------

elif menu == "Data Visualization":

    st.header("Business Data Visualization")

    if "business_data" in st.session_state:

        df = st.session_state["business_data"]

        if "Product" in df.columns and "Sales" in df.columns:

            chart_data = df.copy()

            chart_data["Sales"] = pd.to_numeric(
                chart_data["Sales"], errors="coerce"
            )

            product_sales = chart_data.groupby(
                "Product"
            )["Sales"].sum().reset_index()

            fig = px.bar(
                product_sales,
                x="Product",
                y="Sales",
                title="Product Wise Sales"
            )

            st.plotly_chart(fig, use_container_width=True)

            fig2 = px.pie(
                product_sales,
                names="Product",
                values="Sales",
                title="Sales Distribution"
            )

            st.plotly_chart(fig2, use_container_width=True)

        else:

            st.warning(
                "Dataset must contain Product and Sales columns."
            )

    else:

        st.warning("Please upload a dataset first.")

# ---------------------------------
# 9. AI INSIGHTS
# ---------------------------------

elif menu == "AI Insights":

    st.header("Business Insights")

    if "business_data" in st.session_state:

        df = st.session_state["business_data"]

        if "Sales" in df.columns:

            sales = pd.to_numeric(
                df["Sales"], errors="coerce"
            ).dropna()

            if not sales.empty:

                st.subheader("Automatic Business Summary")

                st.write(
                    f"Total Sales: ₹{sales.sum():,.2f}"
                )

                st.write(
                    f"Average Sales: ₹{sales.mean():,.2f}"
                )

                st.write(
                    f"Highest Sale: ₹{sales.max():,.2f}"
                )

                st.write(
                    f"Lowest Sale: ₹{sales.min():,.2f}"
                )

                st.info(
                    "Business Tip: Monitor product sales "
                    "regularly to identify business opportunities."
                )

        else:

            st.warning("Sales column is required.")

    else:

        st.warning("Please upload a dataset first.")
        # DOCUMENT Q&A - RAG

elif menu == "Document Q&A":

    st.header("📚 AI Document Question Answering")

    st.write(
        "Upload a PDF document and ask questions "
        "based on its content."
    )

    uploaded_pdf = st.file_uploader(
        "Upload PDF Document",
        type=["pdf"],
        key="document_pdf"
    )

    if uploaded_pdf is not None:

        if st.button("Process PDF"):

            with st.spinner("Processing PDF..."):

                try:
                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as temp_file:

                        temp_file.write(uploaded_pdf.getvalue())
                        pdf_path = temp_file.name

                    vectorstore = process_pdf(pdf_path)

                    st.session_state["pdf_vectorstore"] = vectorstore

                    st.success("PDF Processed Successfully!")

                except Exception as e:
                    st.error(f"PDF Error: {e}")

    if "pdf_vectorstore" in st.session_state:

        question = st.text_input(
            "Ask a question about your PDF"
        )

        if st.button("Get AI Answer"):

            if question.strip():

                with st.spinner("Generating AI Answer..."):

                    try:
                        context = search_document(
                            st.session_state["pdf_vectorstore"],
                            question
                        )

                        prompt = f"""
                        Answer using only the following PDF information.

                        PDF Information:
                        {context}

                        Question:
                        {question}
                        """

                        answer = generate_ai_response(prompt)

                        st.subheader("AI Answer")
                        st.write(answer)

                    except Exception as e:
                        st.error(f"Answer Error: {e}")

            else:
                st.warning("Please enter a question.")
        

# 10. DOWNLOAD REPORT

elif menu == "Download Report":

    st.header("Download Business Report")

    if "business_data" in st.session_state:

        df = st.session_state["business_data"]

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Dataset as CSV",
            data=csv_data,
            file_name="business_report.csv",
            mime="text/csv"
        )

        st.success("Your dataset is ready to download.")

    else:

        st.warning("Please upload a dataset first.")

# FOOTER

st.sidebar.divider()

st.sidebar.caption(
    "AI-Powered Automated Business Report Generator"
)
