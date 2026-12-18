
import streamlit as st
import pymupdf
import pandas as pd

from database.db import (
    initialize_database,
    create_order,
    get_orders,
    get_order_specifications,
    update_specification
)

from modules.ai_extractor import extract_specifications
from modules.validator import validate_specifications
from modules.readiness import calculate_order_readiness


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="WeaveOps",
    page_icon="🧵",
    layout="wide"
)

initialize_database()


# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .hero {
        padding: 28px;
        border-radius: 16px;
        background: linear-gradient(120deg, #102a43, #176b87);
        color: white;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: white;
        font-size: 38px;
    }

    .hero p {
        color: #d9eaf2;
        font-size: 16px;
    }

    div[data-testid="stMetric"] {
        background: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #e4eaf0;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

st.sidebar.title("🧵 WeaveOps")
st.sidebar.caption("AI-powered Production Readiness")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Upload Techpack",
        "Order Details"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Textile manufacturing workflow")


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>WeaveOps</h1>
        <p>From buyer techpacks to production-ready specifications.</p>
    </div>
    """, unsafe_allow_html=True)

    orders = get_orders()

    total_orders = len(orders)

    ready_orders = 0
    pending_orders = 0

    for order in orders:
        specs = get_order_specifications(order["id"])
        readiness = calculate_order_readiness(specs)

        if readiness["production_status"] == "Ready for Production":
            ready_orders += 1
        else:
            pending_orders += 1

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Orders", total_orders)
    col2.metric("Ready for Production", ready_orders)
    col3.metric("Pending Clarification", pending_orders)

    st.subheader("Recent Orders")

    if orders:
        st.dataframe(
            pd.DataFrame(orders),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No orders yet. Upload your first techpack to begin.")

    st.caption("AI-assisted specification analysis and buyer confirmation tracking.")


# ---------------- UPLOAD TECHPACK ----------------

elif page == "Upload Techpack":

    st.title("Upload Buyer Techpack")

    st.write(
        "Upload a PDF techpack to extract and analyse "
        "its production specifications."
    )

    uploaded_file = st.file_uploader(
        "Choose a techpack PDF",
        type=["pdf"]
    )

    order_name = st.text_input(
        "Order / Product Name",
        placeholder="Example: Men's Navy Polo T-Shirt"
    )

    if uploaded_file and st.button(
        "Analyse Techpack",
        type="primary"
    ):

        if not order_name.strip():
            st.error("Please enter an order name.")

        else:

            with st.spinner("Extracting PDF text..."):

                document = pymupdf.open(
                    stream=uploaded_file.getvalue(),
                    filetype="pdf"
                )

                extracted_pages = []

                for page_number, page in enumerate(document, start=1):
                    extracted_pages.append({
                        "page": page_number,
                        "text": page.get_text("text").strip()
                    })

                document.close()

            if not any(page["text"] for page in extracted_pages):
                st.error(
                    "No readable text found. "
                    "This PDF may be scanned or image-based."
                )

            else:

                try:
                    with st.spinner(
                        "Gemini is analysing your techpack..."
                    ):

                        extracted_data = extract_specifications(
                            extracted_pages
                        )

                        validated_specs = validate_specifications(
                            extracted_data
                        )

                        order_id = create_order(
                            order_name.strip(),
                            validated_specs
                        )

                    st.success(
                        f"Analysis completed! Order #{order_id} saved."
                    )

                    st.session_state["selected_order"] = order_id

                    st.subheader("Extracted Specifications")

                    result_data = [
                        spec.model_dump()
                        for spec in validated_specs
                    ]

                    st.dataframe(
                        pd.DataFrame(result_data),
                        use_container_width=True,
                        hide_index=True
                    )

                    st.info(
                        "Go to Order Details to review and confirm "
                        "the extracted specifications."
                    )

                except Exception as error:
                    st.error(f"Analysis failed: {error}")


# ---------------- ORDER DETAILS ----------------

elif page == "Order Details":

    st.title("Order Specification Review")

    orders = get_orders()

    if not orders:
        st.info("No orders available. Upload a techpack first.")

    else:

        order_options = {
            f"#{order['id']} - {order['order_name']}": order["id"]
            for order in orders
        }

        selected_label = st.selectbox(
            "Select an order",
            list(order_options.keys())
        )

        order_id = order_options[selected_label]

        specifications = get_order_specifications(order_id)

        readiness = calculate_order_readiness(specifications)

        col1, col2 = st.columns(2)

        col1.metric(
            "Production Readiness",
            f"{readiness['readiness_percentage']}%"
        )

        col2.metric(
            "Unresolved Critical Fields",
            readiness["unresolved_count"]
        )

        st.subheader(readiness["production_status"])

        st.progress(
            readiness["readiness_percentage"] / 100
        )

        st.divider()

        st.subheader("Specification Confirmation")

        for spec in specifications:

            with st.container(border=True):

                st.markdown(f"**{spec['field_name'].replace('_', ' ').title()}**")

                st.caption(
                    f"Current status: {spec['status']} "
                    f"| Source page: {spec['source_page'] or 'Not available'}"
                )

                if spec["evidence"]:
                    st.write(f"Evidence: {spec['evidence']}")

                if spec["issue"]:
                    st.warning(spec["issue"])

                if spec["clarification_question"]:
                    st.info(spec["clarification_question"])

                new_value = st.text_input(
                    "Specification value",
                    value=spec["value"] or "",
                    key=f"value_{spec['id']}"
                )

                status_options = [
                    "found",
                    "missing",
                    "ambiguous",
                    "conflict",
                    "confirmed",
                    "yet_to_be_confirmed",
                    "not_applicable"
                ]

                current_status = (
                    spec["status"]
                    if spec["status"] in status_options
                    else "missing"
                )

                new_status = st.selectbox(
                    "Confirmation status",
                    status_options,
                    index=status_options.index(current_status),
                    key=f"status_{spec['id']}"
                )

                if st.button(
                    "Save Specification",
                    key=f"save_{spec['id']}"
                ):

                    if new_status == "confirmed" and not new_value.strip():
                        st.error(
                            "A confirmed specification must have a value."
                        )
                    else:
                        update_specification(
                            spec["id"],
                            new_value.strip() or None,
                            new_status
                        )

                        st.success("Specification updated.")
                        st.rerun()

        st.divider()

        st.caption(
            "Only buyer-confirmed or explicitly not-applicable "
            "critical fields count as resolved."
        )
