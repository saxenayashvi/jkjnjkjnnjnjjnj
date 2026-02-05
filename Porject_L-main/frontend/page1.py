import streamlit as st
from pathlib import Path

# ---------------- PAGE CONFIG (must be first) ----------------
st.set_page_config(
    page_title="BI4BI - EY Landing Page",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------- LOAD CSS (by page) ----------------
def load_css(file_path: Path) -> None:
    if file_path.exists():
        with file_path.open("r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

BASE = Path(__file__).parent

# ---------------- SESSION STATE ----------------
if "page" not in st.session_state:
    st.session_state["page"] = "home"

current_page = st.session_state["page"]

# Load the unified CSS for all pages
load_css(BASE / "merged-styles.css")

# ---------------- RENDER: LANDING PAGE ONLY (separate view) ----------------
if current_page == "home":
    st.markdown('<div class="center-wrapper">', unsafe_allow_html=True)
    col_center, = st.columns(1)
    with col_center:
        st.markdown(
            """
            <div class="landing-card">
                <div class="title">BI4BI</div>
                <div class="desc">
                    BI4BI helps analyze existing BI reports, identify redundancies,
                    and provide recommendations to rationalize and modernize<br>
                    legacy BI environments using metadata-driven insights.
                </div>
                <div class="begin-btn-wrapper">
            """,
            unsafe_allow_html=True,
        )
        # Begin: go to Choose Tool view (same app, different content)
        if st.button("Begin", key="begin_btn"):
            st.session_state["page"] = "choose_tool"
            st.rerun()
        st.markdown(
            """
                </div>
                <div class="footer">©️ 2024 EYGM Limited. All Rights Reserved.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- RENDER: CHOOSE TOOL PAGE ONLY (separate view, no landing) ----------------
elif current_page == "choose_tool":
    st.markdown("# Choose Tool")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Tableau"):
            st.session_state["selected_tool"] = "Tableau"
            st.session_state["page"] = "configure"
            st.rerun()
    with col2:
        if st.button("Oracle"):
            st.session_state["selected_tool"] = "Oracle"
            st.session_state["page"] = "configure"
            st.rerun()
    with col3:
        if st.button("Power BI"):
            st.session_state["selected_tool"] = "Power BI"
            st.session_state["page"] = "configure"
            st.rerun()

    col4, col5, col6 = st.columns(3)
    with col4:
        if st.button("SAP"):
            st.session_state["selected_tool"] = "SAP"
            st.session_state["page"] = "configure"
            st.rerun()
    with col5:
        if st.button("Qlik"):
            st.session_state["selected_tool"] = "Qlik"
            st.session_state["page"] = "configure"
            st.rerun()
    with col6:
        if st.button("Looker"):
            st.session_state["selected_tool"] = "Looker"
            st.session_state["page"] = "configure"
            st.rerun()

    st.markdown("<div style='height: 2.5rem;'></div>", unsafe_allow_html=True)
    _, col_back, _ = st.columns([1, 2, 1])
    with col_back:
        if st.button("← Back to Home"):
            st.session_state["page"] = "home"
            st.rerun()

# ---------------- RENDER: CONFIGURE PAGE ----------------
elif current_page == "configure":
    # Render configure UI as a fresh page: do NOT show other tool buttons here.
    from frontend.tab_configure_app import render_configure_page

    selected_tool = st.session_state.get("selected_tool", "Tableau")
    render_configure_page(selected_tool)

else:
    # Fallback: go back to home
    st.session_state["page"] = "home"
    st.rerun()
