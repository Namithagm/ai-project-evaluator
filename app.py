import streamlit as st
import requests
import json

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Project Evaluator",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── Global CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
    background: #080c14 !important;
    color: #e8eaf0 !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stAppViewContainer"] > .main {
    background: #080c14 !important;
    padding: 2rem 3rem !important;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header, [data-testid="stToolbar"] { display: none !important; }

/* Headings */
h1, h2, h3 { font-family: 'Syne', sans-serif !important; }

/* ── Header ── */
.header-wrap {
    text-align: center;
    margin-bottom: 2.8rem;
    padding: 2rem 0 1.5rem;
    background: linear-gradient(135deg, rgba(99,102,241,0.08) 0%, rgba(16,185,129,0.05) 100%);
    border-radius: 20px;
    border: 1px solid rgba(99,102,241,0.15);
}
.header-badge {
    display: inline-block;
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    color: #fff;
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    padding: 4px 14px;
    border-radius: 20px;
    margin-bottom: 0.8rem;
    font-family: 'DM Sans', sans-serif;
    font-weight: 500;
}
.header-title {
    font-size: 2.6rem;
    font-weight: 800;
    background: linear-gradient(135deg, #ffffff 40%, #a5b4fc 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -0.02em;
    line-height: 1.1;
}
.header-sub {
    color: #6b7280;
    font-size: 0.95rem;
    margin-top: 0.5rem;
}

/* ── Input card ── */
.input-card {
    background: linear-gradient(145deg, rgba(255,255,255,0.04), rgba(255,255,255,0.01));
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 1.8rem;
    backdrop-filter: blur(20px);
    height: 100%;
}
.card-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.78rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #6366f1;
    margin-bottom: 0.7rem;
}

/* Streamlit text_area */
[data-testid="stTextArea"] textarea {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px !important;
    color: #e8eaf0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.9rem !important;
    resize: vertical !important;
    padding: 1rem !important;
}
[data-testid="stTextArea"] textarea:focus {
    border-color: rgba(99,102,241,0.5) !important;
    box-shadow: 0 0 0 3px rgba(99,102,241,0.15) !important;
}

/* Streamlit button */
[data-testid="stButton"] > button {
    width: 100% !important;
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.75rem !important;
    letter-spacing: 0.03em !important;
    transition: all 0.2s ease !important;
    cursor: pointer !important;
}
[data-testid="stButton"] > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 25px rgba(99,102,241,0.4) !important;
}

/* ── Score ring ── */
.score-ring-wrap {
    display: flex;
    align-items: center;
    gap: 1.5rem;
    background: linear-gradient(135deg, rgba(99,102,241,0.1), rgba(139,92,246,0.05));
    border: 1px solid rgba(99,102,241,0.25);
    border-radius: 20px;
    padding: 1.5rem 1.8rem;
    margin-bottom: 1.2rem;
}
.score-num {
    font-family: 'Syne', sans-serif;
    font-size: 3.2rem;
    font-weight: 800;
    background: linear-gradient(135deg, #a5b4fc, #6366f1);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1;
}
.score-label { color: #9ca3af; font-size: 0.82rem; }
.score-title { font-family: 'Syne', sans-serif; font-size: 1rem; font-weight: 600; color: #e8eaf0; }

/* ── Glass card ── */
.glass-card {
    background: linear-gradient(145deg, rgba(255,255,255,0.04), rgba(255,255,255,0.01));
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 1.4rem;
    margin-bottom: 1.1rem;
    backdrop-filter: blur(20px);
}
.glass-card-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 0.9rem;
    display: flex;
    align-items: center;
    gap: 0.4rem;
}
.pill-list { display: flex; flex-direction: column; gap: 0.5rem; }
.pill-item {
    background: rgba(255,255,255,0.04);
    border-radius: 8px;
    padding: 0.55rem 0.85rem;
    font-size: 0.85rem;
    color: #d1d5db;
    border-left: 3px solid;
    line-height: 1.4;
}

/* Badges */
.badge-row { display: flex; gap: 0.7rem; flex-wrap: wrap; margin-bottom: 1.2rem; }
.badge {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.4rem 0.9rem;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 500;
    font-family: 'DM Sans', sans-serif;
}
.badge-complexity { background: rgba(251,191,36,0.12); color: #fbbf24; border: 1px solid rgba(251,191,36,0.25); }
.badge-ready-yes  { background: rgba(16,185,129,0.12); color: #10b981; border: 1px solid rgba(16,185,129,0.25); }
.badge-ready-no   { background: rgba(239,68,68,0.12);  color: #ef4444; border: 1px solid rgba(239,68,68,0.25); }

/* Score bar */
.score-bar-bg {
    height: 6px;
    border-radius: 3px;
    background: rgba(255,255,255,0.08);
    margin-top: 0.6rem;
    overflow: hidden;
}
.score-bar-fill {
    height: 100%;
    border-radius: 3px;
    background: linear-gradient(90deg, #6366f1, #10b981);
}

/* Divider */
.divider { border: none; border-top: 1px solid rgba(255,255,255,0.06); margin: 1.2rem 0; }
</style>
""", unsafe_allow_html=True)

# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-wrap">
  <div class="header-badge">⚡ Powered by Groq + LLaMA 3</div>
  <div class="header-title">AI Project Evaluator</div>
  <div class="header-sub">Instant, intelligent feedback on any software project</div>
</div>
""", unsafe_allow_html=True)

# ─── Layout ──────────────────────────────────────────────────────────────────
col_left, col_right = st.columns([1, 1.3], gap="large")

with col_left:
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-label">📋 Project Description</div>', unsafe_allow_html=True)

    project_text = st.text_area(
        label="",
        placeholder=(
            "Describe your project in detail…\n\n"
            "e.g. I built a real-time collaborative whiteboard using WebSockets, "
            "React, and Redis. Users can draw, add sticky notes, and sync live "
            "across devices. Auth via JWT, deployed on Railway."
        ),
        height=320,
        label_visibility="collapsed",
    )

    st.markdown("<br>", unsafe_allow_html=True)
    evaluate_btn = st.button("⚡ Evaluate Project", use_container_width=True)
    st.markdown('<hr class="divider">', unsafe_allow_html=True)

    with st.expander("⚙️ API Settings", expanded=False):
        api_url = st.text_input("Backend URL", value="http://localhost:8000")

    st.markdown("</div>", unsafe_allow_html=True)

# ─── Evaluation Logic ─────────────────────────────────────────────────────────
with col_right:
    if evaluate_btn:
        if not project_text.strip():
            st.warning("Please describe your project first.")
        else:
            with st.spinner("Analyzing your project…"):
                try:
                    resp = requests.post(
                        f"{api_url.rstrip('/')}/evaluate",
                        json={"project": project_text},
                        timeout=30,
                    )
                    resp.raise_for_status()
                    data = resp.json()

                    score         = data.get("score", 0)
                    strengths     = data.get("strengths", [])
                    weaknesses    = data.get("weaknesses", [])
                    complexity    = data.get("complexity", "N/A")
                    interview_rdy = data.get("interview_ready", False)
                    improvements  = data.get("improvements", [])

                    # Score band label
                    if score >= 85:
                        band, band_color = "Excellent", "#10b981"
                    elif score >= 70:
                        band, band_color = "Good", "#6366f1"
                    elif score >= 50:
                        band, band_color = "Fair", "#fbbf24"
                    else:
                        band, band_color = "Needs Work", "#ef4444"

                    # Score card
                    st.markdown(f"""
                    <div class="score-ring-wrap">
                        <div>
                            <div class="score-num">{score}</div>
                            <div class="score-label">out of 100</div>
                            <div class="score-bar-bg"><div class="score-bar-fill" style="width:{score}%"></div></div>
                        </div>
                        <div>
                            <div class="score-title" style="color:{band_color}">{band}</div>
                            <div class="score-label" style="margin-top:0.3rem">Overall Score</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                    # Badges
                    rdy_cls  = "badge-ready-yes" if interview_rdy else "badge-ready-no"
                    rdy_icon = "✅" if interview_rdy else "❌"
                    rdy_lbl  = "Interview Ready" if interview_rdy else "Not Interview Ready"
                    st.markdown(f"""
                    <div class="badge-row">
                        <span class="badge badge-complexity">🎯 {complexity}</span>
                        <span class="badge {rdy_cls}">{rdy_icon} {rdy_lbl}</span>
                    </div>
                    """, unsafe_allow_html=True)

                    # Strengths
                    if strengths:
                        pills = "".join(
                            f'<div class="pill-item" style="border-color:#10b981">✦ {s}</div>'
                            for s in strengths
                        )
                        st.markdown(f"""
                        <div class="glass-card">
                            <div class="glass-card-title" style="color:#10b981">✦ Strengths</div>
                            <div class="pill-list">{pills}</div>
                        </div>
                        """, unsafe_allow_html=True)

                    # Weaknesses
                    if weaknesses:
                        pills = "".join(
                            f'<div class="pill-item" style="border-color:#ef4444">◆ {w}</div>'
                            for w in weaknesses
                        )
                        st.markdown(f"""
                        <div class="glass-card">
                            <div class="glass-card-title" style="color:#ef4444">◆ Weaknesses</div>
                            <div class="pill-list">{pills}</div>
                        </div>
                        """, unsafe_allow_html=True)

                    # Improvements
                    if improvements:
                        pills = "".join(
                            f'<div class="pill-item" style="border-color:#6366f1">→ {i}</div>'
                            for i in improvements
                        )
                        st.markdown(f"""
                        <div class="glass-card">
                            <div class="glass-card-title" style="color:#6366f1">→ Improvements</div>
                            <div class="pill-list">{pills}</div>
                        </div>
                        """, unsafe_allow_html=True)

                    with st.expander("📦 Raw JSON Response"):
                        st.json(data)

                except requests.exceptions.ConnectionError:
                    st.error("❌ Cannot connect to the backend. Make sure FastAPI is running.")
                except requests.exceptions.HTTPError as e:
                    st.error(f"❌ API error: {e.response.text}")
                except Exception as e:
                    st.error(f"❌ Unexpected error: {e}")
    else:
        st.markdown("""
        <div style="
            display:flex; flex-direction:column; align-items:center; justify-content:center;
            height:460px; text-align:center; gap:1rem;
            background: linear-gradient(145deg, rgba(255,255,255,0.025), rgba(255,255,255,0.005));
            border: 1px dashed rgba(255,255,255,0.08); border-radius:20px;
        ">
            <div style="font-size:3rem;">⚡</div>
            <div style="font-family:'Syne',sans-serif; font-size:1.1rem; font-weight:600; color:#e8eaf0;">
                Ready to Evaluate
            </div>
            <div style="color:#6b7280; font-size:0.88rem; max-width:260px; line-height:1.6;">
                Paste your project description on the left and hit <strong>Evaluate</strong>
            </div>
        </div>
        """, unsafe_allow_html=True)
