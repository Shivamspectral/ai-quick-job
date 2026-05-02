import streamlit as st
from agent import run_job_search, run_cover_letter
from tools import extract_resume_text

st.set_page_config(
    page_title="AIquickjob",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=Epilogue:wght@300;400;500&family=IBM+Plex+Mono:wght@400;500&display=swap');

:root {
    --bg: #f5f0e8;
    --surface: #ede8dc;
    --card: #ffffff;
    --border: #d8cfc0;
    --ink: #1a1612;
    --ink2: #3d3530;
    --muted: #8a7f72;
    --accent: #c17f3a;
    --tag-bg: #f0e8d8;
}

* { box-sizing: border-box; }

html, body, .stApp {
    background-color: var(--bg) !important;
    font-family: 'Epilogue', sans-serif;
    color: var(--ink) !important;
}

#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }

.block-container {
    padding-top: 1rem !important;
    padding-bottom: 1rem !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--ink) !important;
    border-right: none !important;
}
[data-testid="stSidebar"] * { color: #e8e2d8 !important; }
[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.06) !important;
    border: 1px dashed rgba(255,255,255,0.18) !important;
    border-radius: 8px !important;
}

.sb-brand {
    font-family: 'Playfair Display', serif;
    font-size: 1.6rem;
    font-weight: 900;
    color: #f5f0e8 !important;
    letter-spacing: -0.5px;
    line-height: 1;
    margin-bottom: 0.2rem;
}
.sb-tag {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #c17f3a !important;
    margin-bottom: 2rem;
}
.sb-section {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: rgba(232,226,216,0.4) !important;
    margin-bottom: 0.6rem;
    margin-top: 1.5rem;
}
.sb-item {
    font-size: 0.8rem;
    color: rgba(232,226,216,0.65) !important;
    padding: 0.3rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.06);
}

/* ── Kill phantom Streamlit gaps ── */
.stMarkdown p:empty, .element-container:empty { display: none !important; }
div[data-testid="stVerticalBlock"] > div > div.stMarkdown:has(p:empty) { display: none !important; }
.stTabs [data-baseweb="tab-panel"] > div > div:first-child { margin-top: 0 !important; }

/* ── Masthead ── */
.masthead {
    border-top: 3px solid var(--ink);
    border-bottom: 1px solid var(--border);
    padding: 0.7rem 0;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 2.5rem;
    gap: 1rem;
}
.masthead-left {}
.masthead-title {
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    font-weight: 900;
    color: var(--ink) !important;
    letter-spacing: -1px;
    line-height: 1;
}
.masthead-tagline {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.6rem;
    color: var(--muted) !important;
    letter-spacing: 1px;
    margin-top: 0.2rem;
}
.masthead-pills {
    display: flex;
    gap: 0.5rem;
    flex-wrap: wrap;
    justify-content: flex-end;
}
.m-pill {
    background: var(--tag-bg);
    border: 1px solid var(--border);
    border-radius: 100px;
    padding: 0.3rem 0.8rem;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.62rem;
    color: var(--ink2) !important;
    letter-spacing: 0.3px;
    white-space: nowrap;
}

/* ── Hero ── */
.hero {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 3rem;
    align-items: center;
    margin-bottom: 2.5rem;
    padding-bottom: 2.5rem;
    border-bottom: 1px solid var(--border);
}
.hero-eyebrow {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--accent) !important;
    margin-bottom: 0.75rem;
}
.hero-headline {
    font-family: 'Playfair Display', serif;
    font-size: clamp(2.2rem, 4vw, 3.4rem);
    font-weight: 900;
    line-height: 1.05;
    color: var(--ink) !important;
    letter-spacing: -1.5px;
    margin-bottom: 1rem;
}
.hero-body {
    font-size: 0.88rem;
    color: var(--muted) !important;
    line-height: 1.7;
    font-weight: 300;
    max-width: 360px;
}
.hero-right {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.75rem;
}
.feat-box {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1.1rem;
    transition: box-shadow 0.2s, border-color 0.2s;
}
.feat-box:hover {
    box-shadow: 0 4px 20px rgba(0,0,0,0.07);
    border-color: var(--accent);
}
.feat-num {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.58rem;
    color: var(--accent) !important;
    letter-spacing: 2px;
    margin-bottom: 0.45rem;
}
.feat-name {
    font-family: 'Playfair Display', serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: var(--ink) !important;
    margin-bottom: 0.25rem;
}
.feat-desc {
    font-size: 0.71rem;
    color: var(--muted) !important;
    line-height: 1.5;
}

/* ── How it works strip ── */
.how-strip {
    background: var(--ink);
    border-radius: 12px;
    padding: 1.5rem 2rem;
    display: flex;
    align-items: center;
    gap: 0;
    margin-bottom: 2rem;
    overflow: hidden;
}
.how-step {
    flex: 1;
    text-align: center;
    position: relative;
}
.how-step:not(:last-child)::after {
    content: '→';
    position: absolute;
    right: -0.5rem;
    top: 50%;
    transform: translateY(-50%);
    color: rgba(255,255,255,0.2);
    font-size: 1.1rem;
}
.how-num {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.55rem;
    letter-spacing: 2px;
    color: var(--accent) !important;
    margin-bottom: 0.3rem;
}
.how-title {
    font-family: 'Playfair Display', serif;
    font-size: 0.9rem;
    font-weight: 700;
    color: #f5f0e8 !important;
    margin-bottom: 0.2rem;
}
.how-desc {
    font-size: 0.68rem;
    color: rgba(232,226,216,0.5) !important;
    line-height: 1.4;
}

/* ── Tip banner ── */
.tip-banner {
    background: var(--tag-bg);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 8px;
    padding: 0.75rem 1.1rem;
    font-size: 0.78rem;
    color: var(--ink2) !important;
    margin-bottom: 1.25rem;
    display: flex;
    align-items: center;
    gap: 0.6rem;
}
.tip-banner b { color: var(--ink) !important; }

/* ── Footer ── */
.footer {
    margin-top: 3rem;
    padding-top: 1.5rem;
    border-top: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.footer-left {
    font-family: 'Playfair Display', serif;
    font-size: 1rem;
    font-weight: 700;
    color: var(--ink) !important;
}
.footer-right {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.6rem;
    color: var(--muted) !important;
    letter-spacing: 1px;
    text-align: right;
    line-height: 1.8;
}
.footer-links {
    display: flex;
    gap: 1.5rem;
    margin-top: 0.75rem;
}
.footer-link {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.62rem;
    color: var(--muted) !important;
    letter-spacing: 1px;
    text-decoration: none;
    border-bottom: 1px solid var(--border);
    padding-bottom: 1px;
}
.search-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: var(--muted) !important;
    margin-bottom: 0.4rem;
}
.stTextInput > div > div > input {
    background: var(--card) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--ink) !important;
    font-family: 'Epilogue', sans-serif !important;
    font-size: 0.95rem !important;
    padding: 0.75rem 1rem !important;
    box-shadow: none !important;
}
.stTextInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(193,127,58,0.12) !important;
}
.stTextInput label { display: none !important; }

/* ── Buttons ── */
.stButton > button {
    background: var(--ink) !important;
    color: #f5f0e8 !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-weight: 500 !important;
    font-size: 0.76rem !important;
    letter-spacing: 1.5px !important;
    text-transform: uppercase !important;
    padding: 0.7rem 1.5rem !important;
    transition: all 0.2s ease !important;
    width: 100% !important;
}
.stButton > button:hover {
    background: var(--accent) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 18px rgba(193,127,58,0.28) !important;
}

/* ── Divider ── */
.rule { border: none; border-top: 1px solid var(--border); margin: 2rem 0; }

/* ── Results header ── */
.results-head {
    font-family: 'Playfair Display', serif;
    font-size: 1.8rem;
    font-weight: 900;
    color: var(--ink) !important;
    letter-spacing: -1px;
    margin-bottom: 0.25rem;
}
.results-sub {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 2px;
    color: var(--accent) !important;
    text-transform: uppercase;
    margin-bottom: 1.5rem;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    padding: 0.25rem !important;
    gap: 0.2rem !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: var(--muted) !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 1px !important;
    text-transform: uppercase !important;
    border-radius: 6px !important;
    padding: 0.5rem 1rem !important;
    border: none !important;
}
.stTabs [aria-selected="true"] {
    background: var(--ink) !important;
    color: #f5f0e8 !important;
}
.stTabs [data-baseweb="tab-panel"] { padding-top: 1.25rem !important; }

/* ── Result card ── */
.result-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1.75rem;
}
.result-card p, .result-card li, .result-card h1,
.result-card h2, .result-card h3, .result-card strong,
.result-card em { color: var(--ink) !important; }
.result-card hr { border-color: var(--border) !important; }

/* ── Upload prompt ── */
.upload-prompt {
    background: var(--tag-bg);
    border: 1.5px dashed var(--accent);
    border-radius: 10px;
    padding: 1.5rem 1.5rem;
    text-align: center;
    margin-top: 1.25rem;
}
.upload-prompt-title {
    font-family: 'Playfair Display', serif;
    font-size: 1rem;
    font-weight: 700;
    color: var(--ink) !important;
    margin-bottom: 0.35rem;
}
.upload-prompt-sub {
    font-size: 0.78rem;
    color: var(--muted) !important;
    line-height: 1.6;
}

/* ── Section label ── */
.section-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--muted) !important;
    border-bottom: 1px solid var(--border);
    padding-bottom: 0.4rem;
    margin-bottom: 1rem;
    margin-top: 1.5rem;
}

/* ── Cover letter ── */
.cover-box {
    background: var(--card);
    border: 1px solid var(--border);
    border-left: 4px solid var(--accent);
    border-radius: 10px;
    padding: 2rem;
    white-space: pre-wrap;
    font-size: 0.88rem;
    line-height: 1.9;
    color: var(--ink2) !important;
    font-family: 'Epilogue', sans-serif;
}

/* ── Download ── */
.stDownloadButton > button {
    background: var(--surface) !important;
    color: var(--ink) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 8px !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 1px !important;
    width: auto !important;
}
.stDownloadButton > button:hover {
    border-color: var(--accent) !important;
    color: var(--accent) !important;
    background: var(--tag-bg) !important;
}

/* ── Spinner ── */
.stSpinner > div { border-top-color: var(--accent) !important; }

/* ── Streamlit file uploader (main area) ── */
[data-testid="stFileUploader"] {
    background: var(--card) !important;
    border: 1.5px dashed var(--border) !important;
    border-radius: 8px !important;
}
[data-testid="stFileUploader"] * { color: var(--ink) !important; }
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────
for key, val in [
    ("results", None),
    ("query", ""),
    ("resume_text", None),
    ("cover_letter", None),
    ("search_done", False),
    ("show_cover_warning", False),
]:
    if key not in st.session_state:
        st.session_state[key] = val

# ── Sidebar ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sb-brand">JobMind</div>', unsafe_allow_html=True)
    st.markdown('<div class="sb-tag">AI Career Engine</div>', unsafe_allow_html=True)

    st.markdown('<div class="sb-section">Upload Resume</div>', unsafe_allow_html=True)
    resume_file = st.file_uploader("Resume PDF", type=["pdf"], label_visibility="collapsed")
    if resume_file:
        st.session_state.resume_text = extract_resume_text(resume_file.read())
        st.success("✅ Resume ready")

    st.markdown('<div class="sb-section">Capabilities</div>', unsafe_allow_html=True)
    for item in [
        "🔍 Live job search",
        "🛠️ Skills gap analysis",
        "💰 Salary intelligence",
        "📄 Resume match score",
        "✉️ Cover letter writer",
    ]:
        st.markdown(f'<div class="sb-item">{item}</div>', unsafe_allow_html=True)

# ── Masthead ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="masthead">
    <div class="masthead-left">
        <div class="masthead-title">AIquickjob</div>
        <div class="masthead-tagline">Your unfair advantage in the job market</div>
    </div>
    <div class="masthead-pills">
        <span class="m-pill">🔴 Live Data</span>
        <span class="m-pill">⚡ ~30s Search</span>
        <span class="m-pill">🇮🇳 India Focused</span>
        <span class="m-pill">🆓 Free to Use</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-left">
        <div class="hero-eyebrow">Vol. 1 — Job Intelligence</div>
        <div class="hero-headline">Find Jobs<br>Smarter,<br>Faster.</div>
        <div class="hero-body">Real-time listings. Skills analysis. Salary data. Resume matching — all from a single search query.</div>
    </div>
    <div class="hero-right">
        <div class="feat-box">
            <div class="feat-num">01</div>
            <div class="feat-name">Live Jobs</div>
            <div class="feat-desc">Fresh listings scraped from the web</div>
        </div>
        <div class="feat-box">
            <div class="feat-num">02</div>
            <div class="feat-name">Skills Map</div>
            <div class="feat-desc">Must-have vs nice-to-have breakdown</div>
        </div>
        <div class="feat-box">
            <div class="feat-num">03</div>
            <div class="feat-name">Salary Intel</div>
            <div class="feat-desc">Fresher to senior ₹LPA ranges</div>
        </div>
        <div class="feat-box">
            <div class="feat-num">04</div>
            <div class="feat-name">Resume AI</div>
            <div class="feat-desc">Match score + cover letter gen</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── How it works strip ───────────────────────────────────────────────────
st.markdown("""
<div class="how-strip">
    <div class="how-step">
        <div class="how-num">STEP 01</div>
        <div class="how-title">Type a Query</div>
        <div class="how-desc">Role + level + city<br>e.g. "ML engineer Bangalore"</div>
    </div>
    <div class="how-step">
        <div class="how-num">STEP 02</div>
        <div class="how-title">AI Searches Live</div>
        <div class="how-desc">Pulls real listings<br>from across the web</div>
    </div>
    <div class="how-step">
        <div class="how-num">STEP 03</div>
        <div class="how-title">Get Intelligence</div>
        <div class="how-desc">Jobs · Skills · Salary<br>all structured for you</div>
    </div>
    <div class="how-step">
        <div class="how-num">STEP 04</div>
        <div class="how-title">Upload Resume</div>
        <div class="how-desc">Match score + gap analysis<br>+ instant cover letter</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Tip banner ────────────────────────────────────────────────────────────
st.markdown("""
<div class="tip-banner">
    💡 <span><b>Pro tip:</b> Be specific for better results — include role, experience level, and city. Try <i>"React developer fresher Mumbai"</i> instead of just <i>"developer jobs"</i>.</span>
</div>
""", unsafe_allow_html=True)

# ── Search bar ────────────────────────────────────────────────────────────
st.markdown('<div class="search-label">Search Jobs</div>', unsafe_allow_html=True)
col1, col2 = st.columns([5, 1])
with col1:
    query = st.text_input("q", placeholder='e.g. "Python developer fresher Pune"', label_visibility="collapsed")
with col2:
    search_clicked = st.button("→ Search", use_container_width=True)

# ── Agent run ─────────────────────────────────────────────────────────────
if search_clicked and query:
    st.session_state.query = query
    st.session_state.results = None
    st.session_state.search_done = False
    st.session_state.cover_letter = None
    st.session_state.show_cover_warning = False

    with st.spinner("Searching jobs and building your intelligence report..."):
        results = run_job_search(query, st.session_state.resume_text)
        st.session_state.results = results
        st.session_state.search_done = True

    st.rerun()

# ── Results ───────────────────────────────────────────────────────────────
if st.session_state.search_done and st.session_state.results:
    results = st.session_state.results
    q = st.session_state.query
    has_resume = "resume_match" in results

    st.markdown('<hr class="rule">', unsafe_allow_html=True)
    st.markdown('<div class="results-head">Intelligence Report</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="results-sub">Query → {q}</div>', unsafe_allow_html=True)

    # 4 tabs always shown
    tabs = st.tabs(["💼 Jobs", "🛠️ Skills & Gaps", "💰 Salary", "📄 Resume Match"])

    # ── Tab 1: Jobs ───────────────────────────────────────────────────────
    with tabs[0]:
        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.markdown(results.get("jobs", "No job data found."))
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Tab 2: Skills ─────────────────────────────────────────────────────
    with tabs[1]:
        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.markdown(results.get("skills", "No skills data found."))
        st.markdown('</div>', unsafe_allow_html=True)

        # Nudge to upload resume if not done yet
        if not has_resume:
            st.markdown("""
            <div class="upload-prompt">
                <div class="upload-prompt-title">📄 See Your Personal Skill Gap</div>
                <div class="upload-prompt-sub">Upload your resume in the sidebar to get a personalised match score and gap analysis against these job requirements.</div>
            </div>
            """, unsafe_allow_html=True)

    # ── Tab 3: Salary ─────────────────────────────────────────────────────
    with tabs[2]:
        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.markdown(results.get("salary", "No salary data found."))
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Tab 4: Resume Match ───────────────────────────────────────────────
    with tabs[3]:
        if has_resume:
            st.markdown('<div class="result-card">', unsafe_allow_html=True)
            st.markdown(results.get("resume_match", ""))
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="upload-prompt">
                <div class="upload-prompt-title">📄 Upload Resume to Unlock This Tab</div>
                <div class="upload-prompt-sub">Upload your PDF resume in the sidebar — JobMind will score it against the job requirements, identify skill gaps, and recommend which roles to apply to first.</div>
            </div>
            """, unsafe_allow_html=True)

        # Cover letter — always shown, gated by resume
        st.markdown('<div class="section-label">Cover Letter Generator</div>', unsafe_allow_html=True)

        if st.button("✉️  Generate Cover Letter", use_container_width=True):
            if not st.session_state.resume_text:
                st.session_state.show_cover_warning = True
                st.rerun()
            else:
                st.session_state.show_cover_warning = False
                with st.spinner("Writing your cover letter..."):
                    cl = run_cover_letter(
                        st.session_state.resume_text,
                        results.get("jobs", ""),
                        q
                    )
                    st.session_state.cover_letter = cl
                st.rerun()

        if st.session_state.show_cover_warning:
            st.warning("⬅️  Please upload your resume in the sidebar first, then click Generate Cover Letter again.")

    # ── Cover letter display ──────────────────────────────────────────────
    if st.session_state.cover_letter:
        st.markdown('<hr class="rule">', unsafe_allow_html=True)
        st.markdown('<div class="section-label">Your Cover Letter</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="cover-box">{st.session_state.cover_letter}</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.download_button(
            "⬇️ Download as .txt",
            data=st.session_state.cover_letter,
            file_name="cover_letter.txt",
            mime="text/plain"
        )

# ── Footer ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    <div>
        <div class="footer-left">AIquickjob</div>
        <div class="footer-links">
            <span class="footer-link">Career Intelligence Engine</span>
            <span class="footer-link">India Job Market</span>
            <span class="footer-link">AI-Powered Search</span>
        </div>
    </div>
    <div class="footer-right">
        LIVE JOB DATA · SKILL ANALYSIS<br>
        SALARY INTEL · RESUME MATCHING
    </div>
</div>
""", unsafe_allow_html=True)