import html
import json
import time

import streamlit as st

from src.agent_graph import build_agent_graph


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI Permission Detective",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# =====================================================
# STYLES
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap');

:root {
    --bg: #0B0E11;
    --panel: #12171C;
    --panel-2: #181E25;
    --line: #242C35;
    --text: #E6EBF0;
    --muted: #8A97A6;
    --signal: #4ADE9A;
    --danger: #FF5C6C;
    --warn: #F5B53D;
    --ok: #4ADE9A;
    --mono: 'JetBrains Mono', ui-monospace, Menlo, monospace;
}

html, body, .stApp, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp {
    background-color: var(--bg); color: var(--text);
    background-image:
        linear-gradient(rgba(255,255,255,.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,.025) 1px, transparent 1px);
    background-size: 44px 44px;
}
#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0; }
.block-container { max-width: 100% !important; width: 100%; padding: 2rem 4vw 4rem !important; }

h1, h2, h3, h4 { font-family: 'Space Grotesk', sans-serif !important; color: var(--text) !important; letter-spacing: -0.015em; font-weight: 600 !important; }
p, li, label { color: var(--muted); font-size: 16px; line-height: 1.65; }
hr { border-color: var(--line); margin: 2rem 0; }

/* brand bar */
.brand { display:flex; align-items:center; justify-content:space-between; margin-bottom: 1.4rem; }
.brand-name { font-family:'Space Grotesk',sans-serif; font-weight:700; font-size:19px; color:var(--text); }
.brand-name b { color: var(--signal); font-family: var(--mono); font-weight:500; margin-right:6px; }
.pill { display:inline-flex; align-items:center; gap:8px; padding:6px 14px; border-radius:6px;
        background:rgba(74,222,154,.08); color:var(--signal); font-family:var(--mono); font-size:13px; border:1px solid rgba(74,222,154,.3); }
.dot { width:7px; height:7px; border-radius:50%; background:var(--signal); box-shadow:0 0 8px var(--signal); }

/* hero terminal */
.hero { background: #0F1419; border:1px solid var(--line); border-radius: 12px; overflow:hidden;
        box-shadow: 0 0 0 1px rgba(74,222,154,.06), 0 24px 60px rgba(0,0,0,.45); }
.term-bar { display:flex; align-items:center; gap:7px; padding:11px 16px; background:#151B21; border-bottom:1px solid var(--line); }
.term-bar i { width:11px; height:11px; border-radius:50%; background:#2A333D; display:inline-block; }
.term-bar span { margin-left:10px; font-family:var(--mono); font-size:12.5px; color:var(--muted); }
.term-body { padding: 44px 4vw 46px; position:relative; }
.term-body::after { content:""; position:absolute; inset:0; pointer-events:none;
    background: repeating-linear-gradient(0deg, rgba(255,255,255,.018) 0 1px, transparent 1px 3px); }
.cmd { font-family:var(--mono); font-size:14px; color:var(--signal); margin-bottom:18px; }
.cmd::after { content:"▍"; margin-left:4px; animation: blink 1.1s steps(1) infinite; }
@keyframes blink { 50% { opacity:0; } }
@media (prefers-reduced-motion: reduce) { .cmd::after { animation:none; } }
.hero h1 { font-size: clamp(34px, 3.4vw, 54px) !important; line-height: 1.12; margin: 0 0 14px; max-width: 900px; }
.hero p { font-size: 18px; max-width: 760px; margin: 0 0 22px; color: #A5B1BF !important; }
.log { font-family:var(--mono); font-size:13.5px; color:var(--muted); line-height:1.9; }
.log em { color:var(--signal); font-style:normal; margin-right:8px; }

/* how it works */
.steps { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin-top:14px; }
.step { background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:16px 18px; }
.step .ic { font-family:var(--mono); font-size:13px; color:var(--signal); }
.step b { display:block; color:var(--text); font-size:16px; margin:6px 0 4px; font-family:'Space Grotesk',sans-serif; }
.step span.s { color:var(--muted); font-size:14px; line-height:1.5; }

/* agent panel */
.chip { display:inline-block; padding:4px 11px; margin:0 8px 8px 0; border-radius:5px;
        background:rgba(74,222,154,.07); border:1px solid rgba(74,222,154,.28); color:var(--signal);
        font-family:var(--mono); font-size:13px; }
.agent-name { font-family:'Space Grotesk',sans-serif; font-size:24px; font-weight:600; color:var(--text); }
.agent-id { color:var(--muted); font-family:var(--mono); font-size:13px; }
div[data-testid="stVerticalBlockBorderWrapper"] { background: var(--panel); border-color: var(--line) !important; border-radius: 12px; }

/* inputs */
.stTextArea textarea { background:#0F1419 !important; color:var(--text) !important; font-family:var(--mono) !important;
    border:1px solid var(--line) !important; border-radius:8px !important; font-size:15.5px !important; padding:14px !important; }
.stTextArea textarea:focus { border-color:var(--signal) !important; box-shadow:0 0 0 1px var(--signal) !important; }
.stSelectbox div[data-baseweb="select"] > div { background:#0F1419; border:1px solid var(--line); border-radius:8px; min-height:46px; }
[data-testid="stWidgetLabel"] p { color:var(--text) !important; font-weight:600; font-size:15px; }

.stButton > button, div[data-testid="stDownloadButton"] button {
    border-radius:8px; min-height:54px; font-size:16px; font-weight:700; transition:all .15s; }
.stButton > button[kind="primary"] { background:var(--signal); color:#04130C; border:none; }
.stButton > button[kind="primary"]:hover { background:#7CF0B8; color:#04130C; box-shadow:0 0 22px rgba(74,222,154,.35); }
/* Streamlit wraps the label in <p>, which picked up the muted body-text colour */
.stButton > button[kind="primary"] p,
.stButton > button[kind="primary"] span,
.stButton > button[kind="primary"] div,
.stButton > button[kind="primary"]:hover p { color:#04130C !important; font-weight:700 !important; font-size:17px !important; }
div[data-testid="stDownloadButton"] button p { color:var(--signal) !important; font-weight:700 !important; }
div[data-testid="stDownloadButton"] button { background:transparent; color:var(--signal); border:1px solid var(--signal); }
div[data-testid="stDownloadButton"] button:hover { background:rgba(74,222,154,.1); color:var(--signal); }

/* verdict */
.verdict { border-radius:12px; padding:22px 26px; margin:14px 0 18px; border:1px solid; border-left-width:4px;
           display:flex; gap:20px; align-items:center; background:var(--panel); }
.verdict .vm { flex:1; }
.verdict .k { font-family:var(--mono); font-size:12.5px; color:var(--muted); margin-bottom:4px; }
.verdict .t { font-family:'Space Grotesk',sans-serif; font-size:26px; font-weight:600; color:var(--text); }
.verdict .d { color:var(--muted); font-size:15.5px; margin-top:2px; }
.verdict .ic { font-size:30px; }
.verdict.danger { border-color:rgba(255,92,108,.45); background:linear-gradient(90deg, rgba(255,92,108,.1), var(--panel) 60%); }
.verdict.warn   { border-color:rgba(245,181,61,.45); background:linear-gradient(90deg, rgba(245,181,61,.1), var(--panel) 60%); }
.verdict.ok     { border-color:rgba(74,222,154,.45); background:linear-gradient(90deg, rgba(74,222,154,.1), var(--panel) 60%); }
.meter { min-width:210px; }
.meter .mk { font-family:var(--mono); font-size:12px; color:var(--muted); display:flex; justify-content:space-between; }
.bar { height:8px; background:#1E262E; border-radius:4px; margin:7px 0 0; overflow:hidden; }
.bar span { display:block; height:100%; border-radius:4px; background:var(--signal); }
.verdict.danger .bar span { background:var(--danger); } .verdict.warn .bar span { background:var(--warn); }

/* stats */
.stats { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin-bottom:1.6rem; }
.stat { background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:16px 20px; position:relative; }
.stat::before { content:""; position:absolute; left:-1px; top:-1px; width:14px; height:14px;
                border-left:2px solid var(--signal); border-top:2px solid var(--signal); border-top-left-radius:10px; }
.stat .n { font-family:var(--mono); font-size:34px; font-weight:700; color:var(--text); line-height:1.15; }
.stat .n.danger { color:var(--danger); }
.stat .l { color:var(--muted); font-size:14px; margin-top:4px; }

[data-testid="stMetric"] { background:var(--panel); border:1px solid var(--line); border-radius:10px; padding:16px 18px; }
[data-testid="stMetricValue"] { font-family:var(--mono); color:var(--text); }

/* tabs */
button[data-baseweb="tab"] { font-size:15.5px !important; font-weight:600 !important; padding:14px 18px !important; }
button[data-baseweb="tab"][aria-selected="true"] { color:var(--signal) !important; }
div[data-baseweb="tab-highlight"] { background:var(--signal) !important; }

/* rows */
.row { background:var(--panel); border:1px solid var(--line); border-left:3px solid var(--line);
       border-radius:8px; padding:14px 18px; margin-bottom:10px; }
.row.danger { border-left-color:var(--danger); } .row.warn { border-left-color:var(--warn); }
.row.ok { border-left-color:var(--signal); }
.row .top { display:flex; flex-wrap:wrap; align-items:center; gap:8px; }
.row .name { font-family:var(--mono); color:var(--text); font-size:15px; font-weight:500; margin-right:auto; }
.row .why { color:var(--muted); font-size:15px; margin-top:8px; line-height:1.6; }

.badge { padding:2px 9px; border-radius:4px; font-family:var(--mono); font-size:12px; font-weight:500; border:1px solid; }
.badge.danger { color:var(--danger); border-color:rgba(255,92,108,.45); background:rgba(255,92,108,.1); }
.badge.warn   { color:var(--warn);   border-color:rgba(245,181,61,.45);  background:rgba(245,181,61,.1); }
.badge.ok     { color:var(--signal); border-color:rgba(74,222,154,.4);   background:rgba(74,222,154,.1); }
.badge.neutral{ color:var(--muted);  border-color:var(--line); background:var(--panel-2); }

/* attack path */
.flow { display:flex; flex-wrap:wrap; align-items:center; gap:8px; margin:12px 0 4px; }
.node { background:#0F1419; border:1px solid rgba(255,92,108,.5); color:var(--text);
        border-radius:8px; padding:9px 14px; font-family:var(--mono); font-size:13.5px; }
.node em { color:var(--danger); font-style:normal; margin-right:8px; }
.arrow { color:var(--danger); font-family:var(--mono); font-size:18px; }

.empty { text-align:center; color:var(--muted); font-family:var(--mono); font-size:14px; padding:34px 10px; border:1px dashed var(--line); border-radius:10px; background:var(--panel); }
.footer { text-align:center; color:var(--muted); font-family:var(--mono); font-size:12.5px; margin-top:3rem; }

/* final audit report */
.report-verdict { border:1px solid var(--line); border-left-width:4px; border-radius:12px; padding:20px 26px; margin:6px 0 16px; background:var(--panel); }
.report-verdict .k { font-family:var(--mono); font-size:12.5px; color:var(--muted); margin-bottom:4px; }
.report-verdict .t { font-family:'Space Grotesk',sans-serif; font-size:30px; font-weight:600; color:var(--text); }
.report-verdict.danger { border-color:rgba(255,92,108,.45); background:linear-gradient(90deg, rgba(255,92,108,.1), var(--panel) 60%); }
.report-verdict.warn   { border-color:rgba(245,181,61,.45); background:linear-gradient(90deg, rgba(245,181,61,.1), var(--panel) 60%); }
.report-verdict.ok     { border-color:rgba(74,222,154,.45); background:linear-gradient(90deg, rgba(74,222,154,.1), var(--panel) 60%); }
.stats.five { grid-template-columns:repeat(5,1fr); }
.rec { background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:22px 26px; margin-top:6px; }
.rec .k { font-family:var(--mono); font-size:12.5px; color:var(--muted); margin-bottom:12px; }
.rec .line { font-size:17px; color:var(--text); margin:8px 0; line-height:1.8; }
.rec .tag { display:inline-block; min-width:78px; font-family:var(--mono); font-size:12.5px; font-weight:500; padding:2px 10px; border-radius:4px; margin-right:12px; border:1px solid; text-align:center; }
.rec .keep .tag   { color:var(--signal); border-color:rgba(74,222,154,.4); background:rgba(74,222,154,.1); }
.rec .remove .tag { color:var(--danger); border-color:rgba(255,92,108,.45); background:rgba(255,92,108,.1); }
.rec .review .tag { color:var(--warn); border-color:rgba(245,181,61,.45); background:rgba(245,181,61,.1); }
.rec code { font-family:var(--mono); font-size:.92em; background:#0F1419; border:1px solid var(--line); padding:2px 8px; border-radius:5px; color:var(--text); }
.rec .principle { margin:18px 0 0; padding-top:16px; border-top:1px solid var(--line); color:var(--muted); font-size:16px; }
.rec .principle b { color:var(--signal); font-weight:600; }
@media (max-width: 800px) { .stats.five { grid-template-columns:repeat(2,1fr); } }

@media (max-width: 800px) {
    .steps, .stats { grid-template-columns:repeat(2,1fr); }
    .term-body { padding: 26px 22px; }
    .hero h1 { font-size:30px !important; }
    .verdict { flex-direction:column; align-items:flex-start; }
    .meter { width:100%; }
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# HELPERS
# =====================================================

def esc(value):
    return html.escape(str(value))


def show(markup):
    """Render HTML safely.

    Streamlit's markdown treats any line indented by 4+ spaces (or any
    blank line inside a block) as a code block, which is why raw HTML
    was showing up as text. Stripping indentation and blank lines fixes it.
    """
    flat = "\n".join(line.strip() for line in markup.splitlines() if line.strip())
    st.markdown(flat, unsafe_allow_html=True)


def badge(text, kind="neutral"):
    return f'<span class="badge {kind}">{esc(text)}</span>'


def risk_kind(level):
    level = str(level).lower()
    if level in ("critical", "high"):
        return "danger"
    if level == "medium":
        return "warn"
    if level == "low":
        return "ok"
    return "neutral"


def row(name, kind, badges="", reason=""):
    why = f'<div class="why">{esc(reason)}</div>' if reason else ""
    show(f"""
    <div class="row {kind}">
        <div class="top"><span class="name">{esc(name)}</span>{badges}</div>
        {why}
    </div>
    """)


def empty(message):
    show(f'<div class="empty">{esc(message)}</div>')


@st.cache_resource
def load_graph():
    return build_agent_graph()


def label(item, default="Unnamed item"):
    """Find an item's name under whichever key the agent graph used."""
    for key in ("permission_id", "permission", "permission_name", "name", "id", "resource", "action", "permissions"):
        value = item.get(key)
        if value:
            return ", ".join(map(str, value)) if isinstance(value, (list, tuple)) else str(value)
    return default


def join_names(names):
    items = [f"<code>{esc(n)}</code>" for n in names]
    if len(items) <= 2:
        return " and ".join(items)
    return ", ".join(items[:-1]) + ", and " + items[-1]


def perm_name(item):
    if isinstance(item, dict):
        return item.get("permission_id") or item.get("name") or str(item)
    return str(item)


# =====================================================
# DATA
# =====================================================

with open("data/agent_permissions.json", "r") as file:
    agent_data = json.load(file)

assigned = agent_data.get("assigned_permissions", [])
agent_name = agent_data.get("agent_name") or agent_data.get("name") or "Your AI agent"
agent_id = agent_data.get("agent_id") or agent_data.get("id") or ""


# =====================================================
# HEADER + HERO
# =====================================================

show("""
<div class="brand">
    <span class="brand-name"><b>&gt;_</b>AI Permission Detective</span>
    <span class="pill"><span class="dot"></span>agent online</span>
</div>
<div class="hero">
    <div class="term-bar"><i></i><i></i><i></i><span>permission-detective ~ audit</span></div>
    <div class="term-body">
        <div class="cmd">$ agent audit --scope permissions</div>
        <h1>Find out what your AI agent can do that it shouldn't.</h1>
        <p>Describe the agent's task. We compare it with the permissions the agent
        actually has, then flag the extras, the risks and how to fix them.</p>
        <div class="log">
            <div><em>[1]</em>compare needed and assigned permissions</div>
            <div><em>[2]</em>flag risky permission combinations</div>
            <div><em>[3]</em>trace routes to sensitive data</div>
        </div>
    </div>
</div>
<div class="steps">
    <div class="step"><span class="ic">01</span><b>Describe the task</b><span class="s">Say what the agent is meant to do.</span></div>
    <div class="step"><span class="ic">02</span><b>Compare permissions</b><span class="s">Needed versus currently assigned.</span></div>
    <div class="step"><span class="ic">03</span><b>Check for exposure</b><span class="s">Risky combinations and data leak routes.</span></div>
    <div class="step"><span class="ic">04</span><b>Get a fix list</b><span class="s">Keep, remove or review each permission.</span></div>
</div>
""")

st.write("")
st.write("")


# =====================================================
# AGENT + TASK INPUT
# =====================================================

left, right = st.columns([1, 1.25], gap="large")

with left:
    st.subheader("Agent under review")
    with st.container(border=True):
        show(f"""
        <div class="agent-name">{esc(agent_name)}</div>
        <div class="agent-id">{esc(agent_id)}</div>
        """)
        st.write("")
        st.markdown(f"**{len(assigned)} assigned permissions**")
        if assigned:
            show("".join(f'<span class="chip">{esc(perm_name(p))}</span>' for p in assigned))
        else:
            st.caption("No permissions assigned.")

DEFAULT_TASK = "Read documents and summarize their contents."

with right:
    st.subheader("What should the agent do?")
    task = st.text_area(
        "Describe the task",
        value=DEFAULT_TASK,
        height=130,
        placeholder="Example: Read documents and create a new report.",
        help="Be specific about what the agent can read, create, modify, delete or share.",
    )
    st.caption("Try: share documents externally, delete outdated files, or create and modify company documents.")
    run = st.button("Run security analysis", type="primary", use_container_width=True)


# =====================================================
# RUN ANALYSIS
# =====================================================

if run:
    if not task.strip():
        st.warning("Describe what the agent should do, then run the analysis.")
    else:
        start = time.perf_counter()
        try:
            with st.spinner("Scanning permissions, risks and attack paths…"):
                initial_state = {
                    "task": task.strip(),
                    "required_permissions": [],
                    "assigned_permissions": assigned,
                    "permission_analysis": [],
                    "risk_report": [],
                    "attack_paths": [],
                    "recommendations": [],
                    "audit_result": {},
                }
                result = load_graph().invoke(initial_state)
            st.session_state["analysis_result"] = result
            st.session_state["analyzed_task"] = task.strip()
            st.session_state["execution_time"] = time.perf_counter() - start
        except Exception as error:
            st.error(
                f"The analysis couldn't finish: {error}. "
                "Check that the agent graph and model are running, then try again."
            )


# =====================================================
# RESULTS
# =====================================================

if "analysis_result" in st.session_state:
    result = st.session_state["analysis_result"]
    audit = result["audit_result"]
    summary = audit["risk_summary"]
    excessive = summary.get("excessive_count", 0)
    missing = summary.get("missing_count", 0)
    invalid = summary.get("invalid_count", 0)

    st.markdown("---")
    st.header("Results")
    st.caption(f"Task analyzed: {st.session_state['analyzed_task']}")

    # verdict
    if excessive or invalid:
        kind, icon, title = "danger", "🚨", "Needs review"
        desc = f"{excessive + invalid} permission(s) go beyond what this task requires."
    elif missing:
        kind, icon, title = "warn", "⚠️", "Permissions missing"
        desc = f"{missing} permission(s) the task needs are not assigned."
    else:
        kind, icon, title = "ok", "✅", "Looks good"
        desc = "The agent's permissions match the task. No issues found."

    total = max(len(result["permission_analysis"]), len(assigned), 1)
    over = excessive + invalid
    pct = min(100, round(over / total * 100))

    show(f"""
    <div class="verdict {kind}">
        <span class="ic">{icon}</span>
        <div class="vm">
            <div class="k">audit.status</div>
            <div class="t">{title}</div>
            <div class="d">{esc(desc)}</div>
        </div>
        <div class="meter">
            <div class="mk"><span>over-privileged</span><span>{over} / {total}</span></div>
            <div class="bar"><span style="width:{pct}%"></span></div>
        </div>
    </div>
    """)

    # stats
    show(f"""
    <div class="stats">
        <div class="stat"><div class="n">{len(result['required_permissions'])}</div><div class="l">Permissions needed</div></div>
        <div class="stat"><div class="n {'danger' if excessive else ''}">{excessive}</div><div class="l">Excessive permissions</div></div>
        <div class="stat"><div class="n {'danger' if result['attack_paths'] else ''}">{len(result['attack_paths'])}</div><div class="l">Attack paths</div></div>
        <div class="stat"><div class="n">{st.session_state['execution_time']:.1f}s</div><div class="l">Analysis time</div></div>
    </div>
    """)

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Permissions", "Risks", "Attack paths", "Fixes", "Report",
    ])

    # ---- permissions
    with tab1:
        st.caption("Excessive permissions are listed first.")
        analysis = sorted(
            result["permission_analysis"], key=lambda p: bool(p.get("required", False))
        )
        for p in analysis:
            required = p.get("required", False)
            risk = p.get("risk", "Unknown")
            badges = badge("Needed" if required else "Not needed", "ok" if required else "danger")
            badges += badge(f"{risk} risk", risk_kind(risk))
            if p.get("destructive"):
                badges += badge("Destructive", "warn")
            if p.get("sensitive"):
                badges += badge("Sensitive data", "warn")
            row(label(p), "ok" if required else "danger", badges)

    # ---- risks
    with tab2:
        st.caption("Risks from single permissions and from permissions combined.")
        if result["risk_report"]:
            for r in result["risk_report"]:
                level = r.get("risk_level", "Unknown")
                name = label(r, "Permission combination")
                badges = badge(f"{str(level).title()} risk", risk_kind(level))
                if r.get("destructive"):
                    badges += badge("Destructive", "warn")
                if r.get("sensitive"):
                    badges += badge("Sensitive data", "warn")
                row(name, risk_kind(level), badges, r.get("reason", ""))
        else:
            empty("No security risks found.")

    # ---- attack paths
    with tab3:
        st.caption("Routes through which the agent's permissions could expose data.")
        if result["attack_paths"]:
            for a in result["attack_paths"]:
                level = a.get("risk_level", "Unknown")
                with st.container(border=True):
                    show(f"""
                    <div class="top" style="display:flex;gap:10px;align-items:center">
                        <b style="color:var(--text);font-size:17px">{esc(a.get('path_type', 'Potential exposure'))}</b>
                        {badge(f'{level} risk', risk_kind(level))}
                    </div>
                    """)
                    if a.get("description"):
                        st.write(a["description"])
                    steps = a.get("path", [])
                    parts = '<span class="arrow">→</span>'.join(
                        f'<span class="node"><em>{i}</em>{esc(n)}</span>' for i, n in enumerate(steps, 1)
                    )
                    show(f'<div class="flow">{parts}</div>')
        else:
            empty("No attack paths found.")

    # ---- recommendations
    with tab4:
        st.caption("What to do with each permission to reach least privilege.")
        if result["recommendations"]:
            order = {"remove": 0, "review": 1, "keep": 2}
            items = sorted(
                result["recommendations"],
                key=lambda i: order.get(str(i.get("recommendation", "review")).lower(), 1),
            )
            styles = {"remove": ("danger", "Remove"), "review": ("warn", "Review"), "keep": ("ok", "Keep")}
            for i in items:
                action = str(i.get("recommendation", "review")).lower()
                k, action_label = styles.get(action, ("warn", "Review"))
                row(label(i), k, badge(action_label, k), i.get("reason", ""))
        else:
            empty("No recommendations available.")

    # ---- report
    with tab5:
        st.subheader("Final audit report")

        attack_count = len(result["attack_paths"])
        if excessive or invalid:
            v_kind, v_text = "danger", "Needs attention"
        elif missing:
            v_kind, v_text = "warn", "Needs attention"
        else:
            v_kind, v_text = "ok", "Passed"

        show(f"""
        <div class="report-verdict {v_kind}">
            <div class="k">Security verdict</div>
            <div class="t">{v_text}</div>
        </div>
        """)

        show(f"""
        <div class="stats five">
            <div class="stat"><div class="n">{len(result['required_permissions'])}</div><div class="l">Required permission</div></div>
            <div class="stat"><div class="n {'danger' if excessive else ''}">{excessive}</div><div class="l">Excessive permissions</div></div>
            <div class="stat"><div class="n {'danger' if missing else ''}">{missing}</div><div class="l">Missing permissions</div></div>
            <div class="stat"><div class="n {'danger' if invalid else ''}">{invalid}</div><div class="l">Invalid permissions</div></div>
            <div class="stat"><div class="n {'danger' if attack_count else ''}">{attack_count}</div><div class="l">Modeled attack path</div></div>
        </div>
        """)

        # final recommendation, grouped by action
        keep, remove, review = [], [], []
        for i in result["recommendations"]:
            action = str(i.get("recommendation", "review")).lower()
            {"keep": keep, "remove": remove}.get(action, review).append(label(i))
        if not result["recommendations"]:
            for p in result["permission_analysis"]:
                (keep if p.get("required") else remove).append(label(p))

        lines = ""
        if keep:
            lines += f'<div class="line keep"><span class="tag">Keep</span>{join_names(keep)}</div>'
        if remove:
            lines += f'<div class="line remove"><span class="tag">Remove</span>{join_names(remove)}</div>'
        if review:
            lines += f'<div class="line review"><span class="tag">Review</span>{join_names(review)}</div>'
        if not lines:
            lines = '<div class="line">No changes needed.</div>'

        show(f"""
        <div class="rec">
            <div class="k">Final recommendation</div>
            {lines}
            <p class="principle"><b>Follow the principle of least privilege:</b>
            give the AI agent only the permissions necessary to perform its assigned task.</p>
        </div>
        """)

        # supporting detail
        findings = audit.get("findings", [])
        st.write("")
        with st.expander(f"Detailed findings ({len(findings)})"):
            if findings:
                fkind = {"excessive": "danger", "missing": "warn"}
                for f in findings:
                    t = str(f.get("finding_type", "Finding"))
                    row(
                        label(f),
                        fkind.get(t.lower(), "neutral"),
                        badge(t.title(), fkind.get(t.lower(), "neutral")),
                        f.get("reason", ""),
                    )
            else:
                empty("No audit findings.")
            st.caption("Raw data, for debugging:")
            st.json(findings)

        def plain(names):
            return ", ".join(names)

        report = (
            "AI PERMISSION DETECTIVE - FINAL AUDIT REPORT\n\n"
            f"Task: {st.session_state['analyzed_task']}\n\n"
            f"Security verdict: {v_text}\n"
            f"Required permissions: {len(result['required_permissions'])}\n"
            f"Excessive permissions: {excessive}\n"
            f"Missing permissions: {missing}\n"
            f"Invalid permissions: {invalid}\n"
            f"Modeled attack paths: {attack_count}\n\n"
            "FINAL RECOMMENDATION\n--------------------\n"
        )
        if keep:
            report += f"Keep: {plain(keep)}\n"
        if remove:
            report += f"Remove: {plain(remove)}\n"
        if review:
            report += f"Review: {plain(review)}\n"
        report += (
            "\nFollow the principle of least privilege: give the AI agent only "
            "the permissions necessary to perform its assigned task.\n"
        )

        st.write("")
        st.download_button(
            "Download audit report (.txt)",
            data=report,
            file_name="security_audit_report.txt",
            mime="text/plain",
            use_container_width=True,
        )


show("""
<div class="footer">
    ai-permission-detective // built with Python, Qwen, MCP, LangGraph and NetworkX
</div>
""")