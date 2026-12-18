import html

import pandas as pd
import pymupdf
import streamlit as st

from database.db import (
    initialize_database,
    create_order,
    get_orders,
    get_order_specifications,
    update_specification,
)
from modules.ai_extractor import extract_specifications
from modules.validator import validate_specifications
from modules.readiness import calculate_order_readiness


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="WeaveOps | Production Intelligence",
    page_icon="🧵",
    layout="wide",
    initial_sidebar_state="expanded",
)

initialize_database()


# ---------------- DESIGN SYSTEM ----------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

    :root {
        --ink: #172F35;
        --muted: #718187;
        --teal: #176B63;
        --teal-dark: #104A48;
        --mint: #DDF1E9;
        --canvas: #F5F7F5;
        --line: #E4EBE7;
        --white: #FFFFFF;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        color: var(--ink);
    }

    .stApp {
        background: var(--canvas);
    }

    [data-testid="stHeader"] {
        background: rgba(245,247,245,0.88);
    }

    .block-container {
        max-width: 1440px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background: #102F35;
        border-right: 1px solid rgba(255,255,255,0.06);
    }

    [data-testid="stSidebar"] * {
        color: #EAF3F0;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #AFC5C0;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        padding: 0.55rem 0.7rem;
        border-radius: 10px;
        margin-bottom: 0.25rem;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: rgba(255,255,255,0.08);
    }

    [data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.15);
    }

    h1, h2, h3 {
        font-family: 'Manrope', sans-serif !important;
        letter-spacing: -0.035em;
        color: var(--ink);
    }

    h1 { font-weight: 800 !important; }
    h2, h3 { font-weight: 700 !important; }

    .brand-lockup {
        display: flex;
        align-items: center;
        gap: 11px;
        padding: 0.35rem 0 1.7rem 0;
    }

    .brand-mark {
        width: 42px;
        height: 42px;
        border-radius: 13px;
        display: grid;
        place-items: center;
        background: #DDF1E9;
        color: #104A48;
        font-size: 23px;
    }

    .brand-name {
        font: 800 20px 'Manrope', sans-serif;
        color: white;
        letter-spacing: -0.7px;
    }

    .brand-sub {
        color: #AFC5C0;
        font-size: 11px;
        margin-top: -2px;
    }

    .eyebrow {
        text-transform: uppercase;
        letter-spacing: 0.13em;
        font-size: 10px;
        font-weight: 700;
        color: #6B8580;
        margin-bottom: 7px;
    }

    .hero {
        background: linear-gradient(115deg, #10383B 0%, #176B63 58%, #368778 100%);
        border-radius: 22px;
        padding: 31px 34px;
        color: white;
        margin: 0.2rem 0 1.4rem 0;
        position: relative;
        overflow: hidden;
    }

    .hero:after {
        content: "✳";
        position: absolute;
        right: 35px;
        top: -38px;
        font-size: 190px;
        line-height: 1;
        color: rgba(255,255,255,0.07);
    }

    .hero h1 {
        color: white !important;
        font-size: clamp(28px, 3vw, 40px) !important;
        margin: 0 0 8px 0;
    }

    .hero p {
        color: #D5E9E3;
        font-size: 15px;
        margin: 0;
        max-width: 620px;
    }

    .hero-kicker {
        color: #B7DDD1;
        text-transform: uppercase;
        letter-spacing: 0.14em;
        font-size: 10px;
        font-weight: 700;
        margin-bottom: 12px;
    }

    .section-heading {
        font: 700 19px 'Manrope', sans-serif;
        color: var(--ink);
        margin: 1.25rem 0 0.25rem 0;
    }

    .section-sub {
        color: var(--muted);
        font-size: 13px;
        margin-bottom: 1rem;
    }

    [data-testid="stMetric"] {
        background: white;
        border: 1px solid var(--line);
        border-radius: 16px;
        padding: 17px 19px;
        box-shadow: 0 3px 12px rgba(23,47,53,0.025);
    }

    [data-testid="stMetricLabel"] {
        color: #718187 !important;
        font-size: 12px !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricValue"] {
        color: #173B3B !important;
        font-family: 'Manrope', sans-serif;
        font-weight: 800;
    }

    .panel {
        background: white;
        border: 1px solid var(--line);
        border-radius: 17px;
        padding: 20px 22px;
        margin: 0.6rem 0 1rem 0;
    }

    .panel-title {
        font: 700 15px 'Manrope', sans-serif;
        color: var(--ink);
        margin-bottom: 4px;
    }

    .panel-copy {
        color: var(--muted);
        font-size: 12px;
    }

    .status-pill {
        display: inline-block;
        border-radius: 999px;
        padding: 4px 10px;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 0.02em;
        text-transform: uppercase;
    }

    .status-found, .status-confirmed, .status-not_applicable {
        color: #176044;
        background: #E1F3E9;
    }

    .status-missing, .status-conflict {
        color: #9A3E36;
        background: #FCE9E6;
    }

    .status-ambiguous, .status-yet_to_be_confirmed {
        color: #936016;
        background: #FFF2D9;
    }

    .step-row {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 10px 0;
        border-bottom: 1px solid #EDF1EF;
    }

    .step-row:last-child { border-bottom: 0; }

    .step-icon {
        width: 32px;
        height: 32px;
        border-radius: 10px;
        background: #E8F3EE;
        color: #176B63;
        display: grid;
        place-items: center;
        font-size: 15px;
        flex-shrink: 0;
    }

    .step-label {
        color: #28464A;
        font-size: 13px;
        font-weight: 600;
    }

    .step-note {
        color: #81908F;
        font-size: 11px;
    }

    .empty-state {
        background: white;
        border: 1px dashed #C8D7D1;
        border-radius: 18px;
        text-align: center;
        padding: 38px 20px;
        color: #718187;
    }

    .empty-icon {
        font-size: 30px;
        margin-bottom: 8px;
    }

    div.stButton > button[kind="primary"] {
        background: #176B63;
        border: 1px solid #176B63;
        border-radius: 10px;
        font-weight: 700;
        min-height: 42px;
    }

    div.stButton > button[kind="primary"]:hover {
        background: #104A48;
        border-color: #104A48;
    }

    div.stButton > button {
        border-radius: 10px;
    }

    [data-testid="stFileUploader"] {
        background: #F8FBF9;
        border: 1px dashed #B9CEC5;
        border-radius: 14px;
        padding: 8px;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stSelectbox"] > div > div {
        border-radius: 9px;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--line);
        border-radius: 12px;
        overflow: hidden;
    }

    .footer-note {
        color: #8A9995;
        font-size: 11px;
        padding-top: 1.2rem;
    }

    @media (max-width: 700px) {
        .block-container { padding: 1rem 1rem 2rem 1rem; }
        .hero { padding: 24px 21px; }
        .hero:after { right: -25px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------- SHARED HELPERS ----------------

def status_badge(status):
    safe_status = html.escape(str(status or "missing").lower())
    label = html.escape(str(status or "missing").replace("_", " "))
    return f'<span class="status-pill status-{safe_status}">{label}</span>'


def page_header(kicker, title, description):
    st.markdown(
        f"""
        <div class="eyebrow">{html.escape(kicker)}</div>
        <h1 style="font-size:32px; margin:0 0 5px 0;">{html.escape(title)}</h1>
        <div style="color:#718187; font-size:14px; margin-bottom:22px;">
            {html.escape(description)}
        </div>
        """,
        unsafe_allow_html=True,
    )


def get_dashboard_stats(orders):
    ready = 0
    pending = 0
    readiness_values = []

    for order in orders:
        specs = get_order_specifications(order["id"])
        result = calculate_order_readiness(specs)
        readiness_values.append(result["readiness_percentage"])
        if result["production_status"] == "Ready for Production":
            ready += 1
        else:
            pending += 1

    average = round(sum(readiness_values) / len(readiness_values)) if readiness_values else 0
    return ready, pending, average

def navigate_to_upload():
    """Navigate to the upload page before Streamlit rebuilds the radio widget."""
    st.session_state["main_navigation"] = "Upload Techpack"


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown(
        """
        <div class="brand-lockup">
            <div class="brand-mark">🧵</div>
            <div>
                <div class="brand-name">WeaveOps</div>
                <div class="brand-sub">PRODUCTION INTELLIGENCE</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="eyebrow" style="color:#88A9A1;">WORKSPACE</div>',
        unsafe_allow_html=True,
    )

    page = st.radio(
        "Navigation",
        ["Dashboard", "Upload Techpack", "Order Details"],
        label_visibility="collapsed",
        key="main_navigation",
    )

    st.divider()
    st.markdown(
        """
        <div style="background:rgba(255,255,255,0.07); border:1px solid rgba(255,255,255,0.08); border-radius:12px; padding:13px;">
            <div style="font-size:11px; color:#B9D8CE; font-weight:700; letter-spacing:.08em;">AI-ASSISTED WORKFLOW</div>
            <div style="font-size:11px; color:#AFC5C0; line-height:1.55; margin-top:6px;">
                Turn buyer documents into clear, reviewable production specifications.
            </div>
        </div>
        <div style="color:#77938C; font-size:10px; margin-top:20px;">WEAVEOPS • HACKNORTH EDITION</div>
        """,
        unsafe_allow_html=True,
    )


# ---------------- DASHBOARD ----------------

if page == "Dashboard":
    orders = get_orders()
    ready_orders, pending_orders, average_readiness = get_dashboard_stats(orders)

    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">TEXTILE WORKFLOW, MADE CLEAR</div>
            <h1>From techpack to production-ready.</h1>
            <p>Bring buyer specifications into one workspace. Find gaps early, clarify details, and keep production decisions moving.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="eyebrow">WORKSPACE OVERVIEW</div>', unsafe_allow_html=True)
    metric_cols = st.columns(4)
    metrics = [
        ("Total orders", len(orders), "📦"),
        ("Ready for production", ready_orders, "✓"),
        ("Pending clarification", pending_orders, "◷"),
        ("Average readiness", f"{average_readiness}%", "↗"),
    ]
    for col, (label, value, icon) in zip(metric_cols, metrics):
        with col:
            st.metric(label, value)

    left, right = st.columns([1.45, 1], gap="large")

    with left:
        st.markdown('<div class="section-heading">Recent orders</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">A snapshot of your latest buyer techpacks.</div>', unsafe_allow_html=True)

        if orders:
            rows = []
            for order in orders[:8]:
                specs = get_order_specifications(order["id"])
                readiness = calculate_order_readiness(specs)
                rows.append({
                    "Order": order["order_name"],
                    "Readiness": f'{readiness["readiness_percentage"]}%',
                    "Status": readiness["production_status"],
                })
            st.dataframe(
                pd.DataFrame(rows),
                width="stretch",
                hide_index=True,
                column_config={
                    "Readiness": st.column_config.TextColumn("Readiness"),
                    "Status": st.column_config.TextColumn("Production status"),
                },
            )
        else:
            st.markdown(
                """
                <div class="empty-state">
                    <div class="empty-icon">📄</div>
                    <div style="font-weight:700; color:#29464A;">No orders yet</div>
                    <div style="font-size:12px; margin-top:5px;">Upload your first buyer techpack to start reviewing specifications.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.button(
                "Upload your first techpack",
                type="primary",
                key="empty_upload",
                on_click=navigate_to_upload,
            )

    with right:
        st.markdown('<div class="section-heading">How WeaveOps works</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">A simple path from buyer document to production clarity.</div>', unsafe_allow_html=True)
        st.markdown(
            """
            <div class="panel">
                <div class="step-row">
                    <div class="step-icon">↥</div>
                    <div><div class="step-label">Upload techpack</div><div class="step-note">Start with the buyer's PDF</div></div>
                </div>
                <div class="step-row">
                    <div class="step-icon">✳</div>
                    <div><div class="step-label">AI extracts specifications</div><div class="step-note">Identify values and source evidence</div></div>
                </div>
                <div class="step-row">
                    <div class="step-icon">✓</div>
                    <div><div class="step-label">Review and confirm</div><div class="step-note">Resolve missing or unclear details</div></div>
                </div>
                <div class="step-row">
                    <div class="step-icon">▦</div>
                    <div><div class="step-label">Track production readiness</div><div class="step-note">Know what still needs attention</div></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="footer-note">WeaveOps provides AI-assisted analysis. Always verify extracted specifications with the buyer before production.</div>',
        unsafe_allow_html=True,
    )


# ---------------- UPLOAD TECHPACK ----------------

elif page == "Upload Techpack":
    page_header(
        "DOCUMENT INTAKE",
        "Upload buyer techpack",
        "Extract production details from a PDF and surface the specifications that need review.",
    )

    upload_col, guide_col = st.columns([1.45, 1], gap="large")

    with upload_col:
        st.markdown('<div class="panel-title">New techpack analysis</div>', unsafe_allow_html=True)
        st.markdown('<div class="panel-copy">PDF documents only • Text-based PDFs work best</div>', unsafe_allow_html=True)
        uploaded_file = st.file_uploader(
            "Choose a techpack PDF",
            type=["pdf"],
            help="Upload the buyer's technical pack as a PDF.",
        )
        order_name = st.text_input(
            "Order / Product name",
            placeholder="e.g. Men's Navy Crew Neck T-Shirt",
        )

        analyse_clicked = st.button(
            "✳  Analyse techpack",
            type="primary",
            width="stretch",
            disabled=not uploaded_file,
        )

    with guide_col:
        st.markdown(
            """
            <div class="panel">
                <div class="eyebrow">WHAT WE CHECK</div>
                <div class="panel-title">13 production specification areas</div>
                <div class="panel-copy" style="line-height:1.9; margin-top:10px;">
                    • Fabric type and composition<br>
                    • Yarn count and colour codes<br>
                    • Collar and logo details<br>
                    • Measurements and finishing<br>
                    • Accessories and packing
                </div>
                <hr style="border:0; border-top:1px solid #E8EEEA; margin:15px 0;">
                <div class="panel-copy">WeaveOps does not assume missing details. Unclear values are flagged for human confirmation.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if analyse_clicked and uploaded_file:
        if not order_name.strip():
            st.error("Please enter an order or product name.")
        else:
            try:
                with st.spinner("Reading PDF pages..."):
                    document = pymupdf.open(
                        stream=uploaded_file.getvalue(),
                        filetype="pdf",
                    )
                    extracted_pages = [
                        {"page": number, "text": page.get_text("text").strip()}
                        for number, page in enumerate(document, start=1)
                    ]
                    document.close()

                if not any(item["text"] for item in extracted_pages):
                    st.error("No readable text was found. This may be a scanned or image-only PDF.")
                else:
                    with st.spinner("Gemini is analysing the techpack and extracting specifications..."):
                        extracted_data = extract_specifications(extracted_pages)
                        validated_specs = validate_specifications(extracted_data)
                        order_id = create_order(order_name.strip(), validated_specs)

                    st.success(f"Analysis complete. Order #{order_id} has been created.")
                    result_rows = [spec.model_dump() for spec in validated_specs]
                    found_count = sum(1 for item in validated_specs if item.status == "found")
                    review_count = len(validated_specs) - found_count

                    a, b, c = st.columns(3)
                    a.metric("Fields analysed", len(validated_specs))
                    b.metric("Values detected", found_count)
                    c.metric("Need review", review_count)

                    st.markdown('<div class="section-heading">Extraction results</div>', unsafe_allow_html=True)
                    st.dataframe(
                        pd.DataFrame(result_rows),
                        width="stretch",
                        hide_index=True,
                    )
                    st.info("Next step: open Order Details to review each field and confirm buyer-provided values.")
            except Exception as error:
                st.error(f"Analysis failed: {error}")


# ---------------- ORDER DETAILS ----------------

elif page == "Order Details":
    page_header(
        "ORDER WORKSPACE",
        "Specification review",
        "Review extracted values, resolve open questions, and track readiness for production.",
    )

    orders = get_orders()

    if not orders:
        st.markdown(
            """
            <div class="empty-state">
                <div class="empty-icon">🧾</div>
                <div style="font-weight:700; color:#29464A;">Your order workspace is empty</div>
                <div style="font-size:12px; margin-top:5px;">Upload a buyer techpack to create your first order.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.button(
            "Go to techpack upload",
            type="primary",
            on_click=navigate_to_upload,
        )
    else:
        order_options = {
            f'#{order["id"]}  ·  {order["order_name"]}': order["id"]
            for order in orders
        }
        labels = list(order_options.keys())
        default_index = 0
        selected_id = st.session_state.get("selected_order")
        if selected_id in order_options.values():
            default_index = list(order_options.values()).index(selected_id)

        selected_label = st.selectbox(
            "Choose order",
            labels,
            index=default_index,
        )
        order_id = order_options[selected_label]
        specifications = get_order_specifications(order_id)
        readiness = calculate_order_readiness(specifications)

        st.markdown('<div class="section-heading">Production status</div>', unsafe_allow_html=True)
        status_col, progress_col = st.columns([1, 2], gap="large")
        with status_col:
            st.metric("Production readiness", f'{readiness["readiness_percentage"]}%')
            if readiness["production_status"] == "Ready for Production":
                st.success("Ready for production")
            else:
                st.warning("Pending clarification")
        with progress_col:
            st.markdown('<div class="panel-title">Critical specification completion</div>', unsafe_allow_html=True)
            st.progress(readiness["readiness_percentage"] / 100)
            st.markdown(
                f'<div class="panel-copy">{readiness["unresolved_count"]} critical field(s) still need confirmation or an explicit not-applicable decision.</div>',
                unsafe_allow_html=True,
            )

        st.markdown('<div class="section-heading">Specification checklist</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Review each extracted field. Only confirmed or not-applicable critical fields count as resolved.</div>', unsafe_allow_html=True)

        for spec in specifications:
            field_title = spec["field_name"].replace("_", " ").title()
            with st.container(border=True):
                title_col, badge_col = st.columns([3, 1])
                with title_col:
                    st.markdown(f"**{html.escape(field_title)}**")
                    st.caption(
                        f'Source page: {spec["source_page"] or "Not available"}  ·  '
                        f'{"Critical field" if spec["critical"] else "Non-critical field"}'
                    )
                with badge_col:
                    st.markdown(status_badge(spec["status"]), unsafe_allow_html=True)

                if spec["evidence"]:
                    st.markdown(
                        f'<div class="panel-copy" style="margin:5px 0 8px 0;">Evidence: {html.escape(str(spec["evidence"]))}</div>',
                        unsafe_allow_html=True,
                    )
                if spec["issue"]:
                    st.warning(spec["issue"])
                if spec["clarification_question"]:
                    st.info(spec["clarification_question"])

                value_col, status_col, save_col = st.columns([2, 1.35, 1])
                with value_col:
                    new_value = st.text_input(
                        "Specification value",
                        value=spec["value"] or "",
                        key=f'value_{spec["id"]}',
                    )
                status_options = [
                    "found",
                    "missing",
                    "ambiguous",
                    "conflict",
                    "confirmed",
                    "yet_to_be_confirmed",
                    "not_applicable",
                ]
                current_status = spec["status"] if spec["status"] in status_options else "missing"
                with status_col:
                    new_status = st.selectbox(
                        "Confirmation status",
                        status_options,
                        index=status_options.index(current_status),
                        format_func=lambda value: value.replace("_", " ").title(),
                        key=f'status_{spec["id"]}',
                    )
                with save_col:
                    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)
                    if st.button("Save", key=f'save_{spec["id"]}', width="stretch"):
                        if new_status == "confirmed" and not new_value.strip():
                            st.error("A confirmed specification must have a value.")
                        else:
                            update_specification(
                                spec["id"],
                                new_value.strip() or None,
                                new_status,
                            )
                            st.toast("Specification updated.", icon="✅")
                            st.rerun()

        st.markdown(
            '<div class="footer-note">Production should begin only after the required details have been verified with the buyer.</div>',
            unsafe_allow_html=True,
        )
