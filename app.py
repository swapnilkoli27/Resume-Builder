import streamlit as st
import streamlit.components.v1 as components

from components.form_sections import (
    personal_info_section,
    summary_section,
    experience_section,
    education_section,
    skills_section,
    projects_section,
    certifications_section,
)
from components.preview import render_html_preview
from components.pdf_generator import generate_pdf
from templates.classic import get_classic_css
from templates.modern import get_modern_css
from templates.minimal import get_minimal_css
from utils.validators import check_required_fields

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Resume Builder",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={"About": "Resume Builder built with Streamlit & fpdf2"},
)

# ── Global CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

  /* ── Base ── */
  html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
  }

  /* ── App background ── */
  .stApp {
    background: linear-gradient(135deg, #0d1117 0%, #161b27 50%, #0d1117 100%);
    min-height: 100vh;
  }

  /* ── Sidebar ── */
  section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827 0%, #1e2533 100%) !important;
    border-right: 1px solid #2d3748;
  }
  section[data-testid="stSidebar"] * { color: #e2e8f0 !important; }

  /* ── Main header ── */
  .main-header {
    background: linear-gradient(135deg, #1e3a5f 0%, #2d1b69 100%);
    border-radius: 16px;
    padding: 24px 32px;
    margin-bottom: 24px;
    border: 1px solid #2d3748;
    position: relative;
    overflow: hidden;
  }
  .main-header::before {
    content: "";
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(circle, rgba(108,99,255,0.15) 0%, transparent 60%);
    pointer-events: none;
  }
  .main-header h1 {
    color: #fff !important;
    font-size: 2rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.5px;
    margin: 0;
  }
  .main-header p {
    color: rgba(255,255,255,0.65) !important;
    font-size: 0.95rem;
    margin-top: 6px;
  }

  /* ── Cards / containers ── */
  .form-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
    backdrop-filter: blur(10px);
  }

  /* ── Section tabs ── */
  .stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,0.04) !important;
    border-radius: 12px !important;
    padding: 4px !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    gap: 4px !important;
  }
  .stTabs [data-baseweb="tab"] {
    border-radius: 8px !important;
    color: #94a3b8 !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    padding: 8px 16px !important;
  }
  .stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #1e3a5f, #2d1b69) !important;
    color: #fff !important;
  }

  .stTextInput input, .stTextArea textarea {
    background: #ffffff !important;
    border: 1px solid rgba(0, 0, 0, 0.2) !important;
    border-radius: 8px !important;
    color: #111827 !important;
    font-size: 13px !important;
    transition: border-color 0.2s ease;
  }
  .stTextInput input:focus, .stTextArea textarea:focus {
    border-color: #6c63ff !important;
    box-shadow: 0 0 0 3px rgba(108,99,255,0.2) !important;
  }
  .stTextInput input::placeholder, .stTextArea textarea::placeholder {
    color: rgba(148,163,184,0.5) !important;
  }
  label { color: #94a3b8 !important; font-size: 13px !important; font-weight: 500 !important; }

  /* ── Buttons ── */
  .stButton > button {
    background: linear-gradient(135deg, #1e3a5f, #2d1b69) !important;
    border: 1px solid rgba(108,99,255,0.4) !important;
    border-radius: 8px !important;
    color: #fff !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    transition: all 0.2s ease !important;
    padding: 8px 16px !important;
  }
  .stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 20px rgba(108,99,255,0.35) !important;
    border-color: #6c63ff !important;
  }
  .stDownloadButton > button {
    background: linear-gradient(135deg, #059669, #0d9488) !important;
    border: none !important;
    border-radius: 10px !important;
    color: #fff !important;
    font-weight: 700 !important;
    font-size: 14px !important;
    padding: 12px 24px !important;
    width: 100% !important;
    transition: all 0.2s ease !important;
  }
  .stDownloadButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 24px rgba(5,150,105,0.45) !important;
  }

  /* ── Expanders ── */
  .stExpander {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 10px !important;
    margin-bottom: 8px !important;
  }
  .stExpander summary { color: #e2e8f0 !important; font-weight: 600 !important; }

  /* ── Checkboxes ── */
  .stCheckbox label { color: #94a3b8 !important; }

  /* ── Progress bar ── */
  .progress-bar-wrap {
    background: rgba(255,255,255,0.08);
    border-radius: 20px;
    height: 6px;
    margin: 6px 0 16px;
    overflow: hidden;
  }
  .progress-bar-fill {
    height: 100%;
    border-radius: 20px;
    background: linear-gradient(90deg, #059669, #6c63ff);
    transition: width 0.4s ease;
  }

  /* ── Template card ── */
  .tmpl-card {
    background: rgba(255,255,255,0.04);
    border: 2px solid rgba(255,255,255,0.08);
    border-radius: 10px;
    padding: 12px;
    text-align: center;
    cursor: pointer;
    transition: all 0.2s;
    font-size: 13px;
    color: #94a3b8;
  }
  .tmpl-card.selected {
    border-color: #6c63ff;
    background: rgba(108,99,255,0.12);
    color: #fff;
  }

  /* ── Preview box ── */
  .preview-wrap {
    background: #fff;
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.1);
    overflow: hidden;
    box-shadow: 0 20px 60px rgba(0,0,0,0.5);
  }

  /* ── Divider ── */
  hr { border-color: rgba(255,255,255,0.08) !important; }

  /* ── Section headings in form ── */
  h3 { color: #e2e8f0 !important; font-size: 1rem !important; font-weight: 700 !important; margin-bottom: 12px !important; }

  /* ── Metrics / status pills ── */
  .pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
  }
  .pill-green { background: rgba(5,150,105,0.2); color: #34d399; border: 1px solid rgba(52,211,153,0.3); }
  .pill-red   { background: rgba(239,68,68,0.2); color: #f87171; border: 1px solid rgba(248,113,113,0.3); }
  .pill-blue  { background: rgba(108,99,255,0.2); color: #a5b4fc; border: 1px solid rgba(165,180,252,0.3); }
</style>
""", unsafe_allow_html=True)


# ── Session state init ────────────────────────────────────────────────────────
def init_session_state():
    if "data" not in st.session_state:
        st.session_state.data = {
            "personal": {},
            "summary": "",
            "experience": [],
            "education": [],
            "skills": {"technical": "", "soft": "", "languages": "", "tools": ""},
            "projects": [],
            "certifications": [],
        }
    if "template" not in st.session_state:
        st.session_state.template = "Modern"


init_session_state()

# ── Progress calculation ──────────────────────────────────────────────────────
def calc_progress(data: dict) -> int:
    score = 0
    p = data.get("personal", {})
    if p.get("name"):      score += 15
    if p.get("email"):     score += 10
    if p.get("phone"):     score += 5
    if p.get("linkedin"):  score += 5
    if data.get("summary", "").strip():                  score += 15
    if data.get("experience"):                           score += 20
    if data.get("education"):                            score += 15
    if any(v.strip() for v in data.get("skills", {}).values()): score += 10
    if data.get("projects"):                             score += 5
    return min(score, 100)


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 📄 Resume Builder")
    st.markdown("---")

    # Template selector
    st.markdown("### 🎨 Template")
    templates = {"Modern": "🌟", "Classic": "📋", "Minimal": "✏️"}
    for tmpl_name, icon in templates.items():
        selected = st.session_state.template == tmpl_name
        btn_label = f"{icon} {tmpl_name} {'✓' if selected else ''}"
        if st.button(btn_label, key=f"tmpl_{tmpl_name}",
                     help=f"Switch to {tmpl_name} template",
                     use_container_width=True):
            st.session_state.template = tmpl_name
            st.rerun()

    st.markdown("---")

    # Progress bar
    progress = calc_progress(st.session_state.data)
    st.markdown("### 📊 Completion")
    st.markdown(f"""
    <div class="progress-bar-wrap">
      <div class="progress-bar-fill" style="width:{progress}%"></div>
    </div>
    """, unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        color = "pill-green" if progress >= 70 else "pill-blue"
        st.markdown(f'<span class="pill {color}">⚡ {progress}%</span>', unsafe_allow_html=True)
    with col_b:
        if progress == 100:
            st.markdown('<span class="pill pill-green">🏆 Done!</span>', unsafe_allow_html=True)
        elif progress >= 50:
            st.markdown('<span class="pill pill-blue">🔄 Good</span>', unsafe_allow_html=True)
        else:
            st.markdown('<span class="pill pill-red">📝 Fill more</span>', unsafe_allow_html=True)

    st.markdown("---")

    # Validation check + PDF download
    st.markdown("### 📥 Export PDF")
    missing = check_required_fields(st.session_state.data)
    if missing:
        st.warning(f"⚠️ Required: {', '.join(missing)}")
    else:
        template_map = {"Modern": "Modern", "Classic": "Classic", "Minimal": "Minimal"}
        try:
            pdf_bytes = generate_pdf(st.session_state.data, template_map[st.session_state.template])
            name = st.session_state.data["personal"].get("name", "Resume").replace(" ", "_")
            st.download_button(
                label="📄 Download PDF",
                data=pdf_bytes,
                file_name=f"{name}_Resume.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
        except Exception as e:
            st.error(f"PDF error: {e}")

    st.markdown("---")
    st.markdown("### 💡 Tips")
    st.info("Fill **Personal Info** first, then work through each tab. The preview updates live! 🚀")

    # Reset button
    if st.button("🔄 Reset All", use_container_width=True, help="Clear all resume data"):
        st.session_state.data = {
            "personal": {},
            "summary": "",
            "experience": [],
            "education": [],
            "skills": {"technical": "", "soft": "", "languages": "", "tools": ""},
            "projects": [],
            "certifications": [],
        }
        st.rerun()


# ── Main Layout ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
  <h1>📄 Resume Builder</h1>
  <p>Create a professional, polished resume in minutes. Fill in your details on the left and see the live preview on the right.</p>
</div>
""", unsafe_allow_html=True)

form_col, preview_col = st.columns([1, 1], gap="large")

# ── Form column ───────────────────────────────────────────────────────────────
with form_col:
    st.markdown("### ✏️ Your Details")

    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "👤 Info", "📝 Summary", "💼 Experience",
        "🎓 Education", "🛠️ Skills", "🚀 Projects", "🏆 Certs"
    ])

    with tab1:
        st.markdown('<div class="form-card">', unsafe_allow_html=True)
        personal_info_section()
        st.markdown('</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="form-card">', unsafe_allow_html=True)
        summary_section()
        st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="form-card">', unsafe_allow_html=True)
        experience_section()
        st.markdown('</div>', unsafe_allow_html=True)

    with tab4:
        st.markdown('<div class="form-card">', unsafe_allow_html=True)
        education_section()
        st.markdown('</div>', unsafe_allow_html=True)

    with tab5:
        st.markdown('<div class="form-card">', unsafe_allow_html=True)
        skills_section()
        st.markdown('</div>', unsafe_allow_html=True)

    with tab6:
        st.markdown('<div class="form-card">', unsafe_allow_html=True)
        projects_section()
        st.markdown('</div>', unsafe_allow_html=True)

    with tab7:
        st.markdown('<div class="form-card">', unsafe_allow_html=True)
        certifications_section()
        st.markdown('</div>', unsafe_allow_html=True)


# ── Preview column ────────────────────────────────────────────────────────────
with preview_col:
    # Template badge
    tmpl = st.session_state.template
    badge_color = {"Modern": "#6c63ff", "Classic": "#1a3a5c", "Minimal": "#555"}[tmpl]
    st.markdown(
        f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">'
        f'<h3 style="margin:0!important;">👁️ Live Preview</h3>'
        f'<span style="background:{badge_color}22;color:{badge_color};border:1px solid {badge_color}44;'
        f'padding:4px 12px;border-radius:20px;font-size:12px;font-weight:700">'
        f'{tmpl} Template</span></div>',
        unsafe_allow_html=True
    )

    # Get CSS for selected template
    css_fn = {"Modern": get_modern_css, "Classic": get_classic_css, "Minimal": get_minimal_css}
    css = css_fn[tmpl]()

    # Render HTML
    html_content = render_html_preview(st.session_state.data, tmpl.lower(), css)

    st.markdown('<div class="preview-wrap">', unsafe_allow_html=True)
    components.html(html_content, height=900, scrolling=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Quick stats
    st.markdown("---")
    data = st.session_state.data
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Experience", len(data.get("experience", [])), label_visibility="visible")
    with c2:
        st.metric("Education", len(data.get("education", [])))
    with c3:
        st.metric("Projects", len(data.get("projects", [])))
    with c4:
        st.metric("Certs", len(data.get("certifications", [])))
