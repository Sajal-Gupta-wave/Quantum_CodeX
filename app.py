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
    page_icon=":material/texture:",
    layout="wide",
    initial_sidebar_state="expanded",
)

initialize_database()


# ---------------- DESIGN SYSTEM ----------------

st.markdown(
    """
    <style>
    :root {
        --ink: #29332D;
        --muted: #687168;
        --teal: #365C4D;
        --teal-dark: #263F34;
        --mint: #DFE6D9;
        --canvas: #F2EEE4;
        --line: #DCD5C8;
        --white: #FBF9F3;
        --clay: #A9573B;
        --sidebar: #263A31;
    }

    html, body, [class*="css"] {
        font-family: "Segoe UI", sans-serif;
        color: var(--ink);
    }

    .stApp {
        background: var(--canvas);
    }

    [data-testid="stHeader"] {
        background: rgba(242,238,228,0.94);
    }

    .block-container {
        max-width: 1440px;
        padding-top: 28px;
        padding-bottom: 40px;
    }

    [data-testid="stSidebar"] {
        background: var(--sidebar);
        border-right: 1px solid #40564A;
    }

    [data-testid="stSidebar"] * {
        color: #F1EEE4;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #C1C9BC;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        padding: 8px 12px;
        border-radius: 8px;
        margin-bottom: 4px;
    }

    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: #31483C;
    }

    [data-testid="stSidebar"] hr {
        border-color: #40564A;
    }

    h1, h2, h3 {
        font-family: Georgia, serif !important;
        letter-spacing: 0;
        color: var(--ink);
    }

    h1 { font-weight: 500 !important; }
    h2, h3 { font-weight: 500 !important; }

    .brand-lockup {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 4px 0 24px 0;
    }

    .brand-mark {
        width: 40px;
        height: 40px;
        border-radius: 8px;
        position: relative;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 3px;
        background: var(--mint);
    }

    .brand-mark span {
        display: block;
        width: 3px;
        height: 20px;
        border-radius: 2px;
        background: var(--teal-dark);
    }

    .brand-mark span:nth-child(2) {
        height: 28px;
        background: var(--clay);
    }

    .brand-mark span:nth-child(3) {
        height: 15px;
    }

    .brand-mark span:nth-child(4) {
        position: absolute;
        width: 22px;
        height: 3px;
        top: 18px;
        background: var(--teal-dark);
    }

    .brand-name {
        font: 600 20px "Segoe UI", sans-serif;
        color: white;
    }

    .brand-sub {
        color: #C1C9BC;
        font-size: 12px;
        margin-top: 0;
    }

    .eyebrow {
        font-size: 12px;
        font-weight: 500;
        color: var(--muted);
        margin-bottom: 8px;
    }

    .hero {
        background: var(--teal-dark);
        border-radius: 12px;
        padding: 32px;
        color: white;
        margin: 0 0 24px 0;
        position: relative;
        overflow: hidden;
        isolation: isolate;
    }

    .hero::before {
        content: "";
        position: absolute;
        z-index: -1;
        inset: 0;
        opacity: 0.16;
        background-image:
            repeating-linear-gradient(90deg, transparent 0 15px, #E9E4D5 15px 16px),
            repeating-linear-gradient(0deg, transparent 0 15px, #E9E4D5 15px 16px);
        background-size: 32px 32px;
        pointer-events: none;
    }

    .hero::after {
        content: "";
        position: absolute;
        z-index: -1;
        top: 0;
        bottom: 0;
        left: 0;
        width: 1px;
        background: rgba(223, 185, 143, 0.5);
        animation: shuttle-pass 38s linear infinite;
        pointer-events: none;
    }

    @keyframes shuttle-pass {
        0%, 100% { transform: translateX(-1px); opacity: 0; }
        6%, 94% { opacity: 0.55; }
        99% { transform: translateX(100vw); opacity: 0; }
    }

    .hero h1 {
        color: white !important;
        font-size: clamp(28px, 3vw, 36px) !important;
        margin: 0 0 12px 0;
    }

    .hero p {
        color: #E0E6DB;
        font-size: 16px;
        margin: 0;
        max-width: 680px;
        line-height: 1.5;
    }

    .hero-kicker {
        color: #D5DDCF;
        font-size: 13px;
        font-weight: 500;
        margin-bottom: 12px;
    }

    .section-heading {
        font: 600 20px Georgia, serif;
        color: var(--ink);
        margin: 24px 0 4px 0;
    }

    .section-sub {
        color: var(--muted);
        font-size: 14px;
        margin-bottom: 16px;
    }

    [data-testid="stMetric"] {
        background: transparent;
        border: 0;
        border-bottom: 1px solid var(--line);
        border-radius: 0;
        padding: 8px 8px 16px;
        box-shadow: none;
    }

    [data-testid="stMetricLabel"] {
        color: var(--muted) !important;
        font-size: 13px !important;
        font-weight: 500 !important;
    }

    [data-testid="stMetricValue"] {
        color: var(--teal-dark) !important;
        font-family: Georgia, serif;
        font-weight: 500;
    }

    .panel {
        background: var(--white);
        border: 1px solid var(--line);
        border-radius: 12px;
        padding: 20px;
        margin: 8px 0 16px 0;
    }

    .panel-title {
        font: 600 16px Georgia, serif;
        color: var(--ink);
        margin-bottom: 4px;
    }

    .panel-copy {
        color: var(--muted);
        font-size: 12px;
    }

    .status-pill {
        display: inline-block;
        border-radius: 4px;
        padding: 4px 8px;
        font-size: 12px;
        font-weight: 600;
    }

    .status-found, .status-confirmed, .status-not_applicable {
        color: #2D563D;
        background: #E2E9DD;
    }

    .status-missing, .status-conflict {
        color: #873E2F;
        background: #F2E2D9;
    }

    .status-ambiguous, .status-yet_to_be_confirmed {
        color: #795526;
        background: #EFE7D6;
    }

    .step-row {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 12px 0;
        border-bottom: 1px solid var(--line);
    }

    .step-row:last-child { border-bottom: 0; }

    .step-icon {
        width: 36px;
        height: 24px;
        color: var(--clay);
        display: grid;
        place-items: center;
        font: 600 12px "Segoe UI", sans-serif;
        flex-shrink: 0;
    }

    .step-label {
        color: var(--ink);
        font-size: 14px;
        font-weight: 600;
    }

    .step-note {
        color: var(--muted);
        font-size: 12px;
    }

    .spec-divider {
        height: 1px;
        background: var(--line);
        margin: 12px 0 20px;
    }

    .empty-state {
        background: var(--white);
        border: 1px solid var(--line);
        border-radius: 12px;
        text-align: center;
        padding: 32px 20px;
        color: var(--muted);
    }

    .empty-icon {
        width: 32px;
        height: 3px;
        margin: 0 auto 16px;
        background: var(--clay);
    }

    div.stButton > button[kind="primary"] {
        background: var(--teal);
        border: 1px solid var(--teal);
        border-radius: 8px;
        font-weight: 600;
        min-height: 44px;
    }

    div.stButton > button[kind="primary"]:hover {
        background: var(--teal-dark);
        border-color: var(--teal-dark);
    }

    div.stButton > button {
        border-radius: 8px;
    }

    [data-testid="stFileUploader"] {
        background: #F6F2E9;
        border: 1px dashed #BEB7A8;
        border-radius: 8px;
        padding: 12px;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stSelectbox"] > div > div {
        border-radius: 8px;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid var(--line);
        border-radius: 8px;
        overflow: hidden;
    }

    .footer-note {
        color: var(--muted);
        font-size: 12px;
        padding-top: 20px;
    }

    @media (max-width: 700px) {
        .block-container { padding: 16px 16px 32px 16px; }
        .hero { padding: 24px 20px; }
    }

    @media (prefers-reduced-motion: reduce) {
        .hero::after { animation: none; opacity: 0; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------- SHARED HELPERS ----------------

def status_badge(status):
    safe_status = html.escape(str(status or "missing").lower())
    label = html.escape(str(status or "missing").replace("_", " ").capitalize())
    return f'<span class="status-pill status-{safe_status}">{label}</span>'


def page_header(kicker, title, description):
    st.markdown(
        f"""
        <div class="eyebrow">{html.escape(kicker)}</div>
        <h1 style="font-size:32px; margin:0 0 5px 0;">{html.escape(title)}</h1>
        <div style="color:#687168; font-size:14px; margin-bottom:24px;">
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
            <div class="brand-mark" aria-hidden="true"><span></span><span></span><span></span><span></span></div>
            <div>
                <div class="brand-name">WeaveOps</div>
                <div class="brand-sub">Production intelligence</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="eyebrow" style="color:#C1C9BC;">Workspace</div>',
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
        <div style="color:#C1C9BC; font-size:12px; line-height:1.6; margin-top:20px;">
            Buyer PDF → field evidence → production review
        </div>
        <div style="color:#A7B2A5; font-size:12px; margin-top:16px;">WeaveOps · HackNorth Edition</div>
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
            <div class="hero-kicker">Techpack review · 13 specification areas</div>
            <h1>Check the details before production.</h1>
            <p>Extract fields from buyer PDFs, review their supporting evidence, and track what still needs confirmation.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="eyebrow">Workspace overview</div>', unsafe_allow_html=True)
    metric_cols = st.columns(4)
    metrics = [
        ("Total orders", len(orders)),
        ("Ready for production", ready_orders),
        ("Pending clarification", pending_orders),
        ("Average readiness", f"{average_readiness}%"),
    ]
    for col, (label, value) in zip(metric_cols, metrics):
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
                    <div class="empty-icon"></div>
                    <div style="font-weight:600; color:#29332D;">No orders yet</div>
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
        st.markdown('<div class="section-heading">From PDF to review</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">A simple path from buyer document to production clarity.</div>', unsafe_allow_html=True)
        st.markdown(
            """
            <div class="panel">
                <div class="step-row">
                    <div class="step-icon">01</div>
                    <div><div class="step-label">Upload techpack</div><div class="step-note">Start with the buyer's PDF</div></div>
                </div>
                <div class="step-row">
                    <div class="step-icon">02</div>
                    <div><div class="step-label">AI extracts specifications</div><div class="step-note">Identify values and source evidence</div></div>
                </div>
                <div class="step-row">
                    <div class="step-icon">03</div>
                    <div><div class="step-label">Review and confirm</div><div class="step-note">Resolve missing or unclear details</div></div>
                </div>
                <div class="step-row">
                    <div class="step-icon">04</div>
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
        "Document intake",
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
            "Analyse techpack",
            type="primary",
            width="stretch",
            disabled=not uploaded_file,
        )

    with guide_col:
        st.markdown(
            """
            <div class="panel">
                <div class="eyebrow">What we check</div>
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
                print("[WEAVEOPS] Upload handler started.", flush=True)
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
                print(
                    f"[WEAVEOPS] PDF text extraction complete | "
                    f"pages={len(extracted_pages)} | "
                    f"chars={sum(len(item['text']) for item in extracted_pages)}",
                    flush=True,
                )

                if not any(item["text"] for item in extracted_pages):
                    st.error("No readable text was found. This may be a scanned or image-only PDF.")
                else:
                    analysis_status = st.empty()
                    analysis_status.info(
                        "Gemini is analysing the techpack and extracting specifications..."
                    )

                    extracted_data = extract_specifications(extracted_pages)
                    print("[WEAVEOPS] Starting Pydantic validation.", flush=True)

                    validated_specs = validate_specifications(extracted_data)
                    print(
                        f"[WEAVEOPS] Validation complete | "
                        f"specifications={len(validated_specs)}",
                        flush=True,
                    )

                    print("[WEAVEOPS] Starting SQLite order save.", flush=True)
                    order_id = create_order(order_name.strip(), validated_specs)
                    print(
                        f"[WEAVEOPS] SQLite save complete | order_id={order_id}",
                        flush=True,
                    )

                    analysis_status.empty()
                    print("[WEAVEOPS] Analysis status cleared; rendering results.", flush=True)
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
                print(
                    f"[WEAVEOPS] Upload pipeline failed | "
                    f"{type(error).__name__}: {error}",
                    flush=True,
                )
                st.error(f"Analysis failed: {error}")


# ---------------- ORDER DETAILS ----------------

elif page == "Order Details":
    page_header(
        "Order workspace",
        "Specification review",
        "Review extracted values, resolve open questions, and track readiness for production.",
    )

    orders = get_orders()

    if not orders:
        st.markdown(
            """
            <div class="empty-state">
                <div class="empty-icon"></div>
                <div style="font-weight:600; color:#29332D;">Your order workspace is empty</div>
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
            field_title = spec["field_name"].replace("_", " ").capitalize()
            with st.container():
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
                        f'<div class="panel-copy" style="margin:8px 0;">Evidence: {html.escape(str(spec["evidence"]))}</div>',
                        unsafe_allow_html=True,
                    )
                if spec["issue"]:
                    st.warning(spec["issue"])
                if spec["clarification_question"]:
                    st.markdown(
                        f'<div class="panel-copy"><strong>Clarification question</strong><br>{html.escape(str(spec["clarification_question"]))}</div>',
                        unsafe_allow_html=True,
                    )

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
                    st.markdown('<div style="height:24px"></div>', unsafe_allow_html=True)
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

            st.markdown('<div class="spec-divider"></div>', unsafe_allow_html=True)

        st.markdown(
            '<div class="footer-note">Production should begin only after the required details have been verified with the buyer.</div>',
            unsafe_allow_html=True,
        )
