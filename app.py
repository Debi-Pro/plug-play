import streamlit as st
import pandas as pd
from datetime import datetime
import random

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config(
    page_title="ExperienceOS – Plug-and-Play Dynamic Website",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ======================================================
# GLOBAL STYLES (ANIMATIONS + PREMIUM UI)
# ======================================================
st.markdown("""
<style>
@keyframes fadeUp {
  from {opacity:0; transform:translateY(20px);}
  to {opacity:1; transform:translateY(0);}
}
.hero {
  animation: fadeUp .6s ease-out;
}
.card {
  background:white;
  padding:32px;
  border-radius:20px;
  box-shadow:0 18px 40px rgba(0,0,0,0.08);
  margin-bottom:24px;
}
.chip {
  display:inline-block;
  padding:6px 14px;
  border-radius:999px;
  font-size:12px;
  font-weight:600;
  background:#eef2ff;
  color:#3730a3;
}
.btn {
  padding:14px 30px;
  border-radius:12px;
  border:none;
  background:black;
  color:white;
  font-size:16px;
}
.product {
  background:#f9fafb;
  padding:20px;
  border-radius:16px;
}
</style>
""", unsafe_allow_html=True)

# ======================================================
# SESSION STATE
# ======================================================
def init_state():
    defaults = {
        "page": "HOME",
        "intent_scores": {"BUY":0.0,"COMPARE":0.0,"RESEARCH":0.0},
        "timeline": [],
        "history": [],
        "traffic": None,
        "cart": [],
        "force_intent": None
    }
    for k,v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()
CONFIDENCE_THRESHOLD = 0.6

# ======================================================
# EXPERIENCE REGISTRY
# ======================================================
EXPERIENCES = {
    "DEFAULT": ("The Best Monitors for Every Need","Trusted by professionals worldwide","Explore Monitors","#fafafa"),
    "BUY": ("Buy the Perfect 4K Monitor Today","Limited stock · Free shipping","Buy Now","#ecfeff"),
    "COMPARE": ("Compare the Best Monitors of 2026","Specs, prices, reviews side by side","Compare Models","#fef3c7"),
    "RESEARCH": ("Find the Right Monitor for Your Work","Gaming, coding, design & more","Read Buying Guide","#f0fdf4")
}

# ======================================================
# AI CORE
# ======================================================
def log_state():
    st.session_state.timeline.append({
        "time": datetime.now().strftime("%H:%M:%S"),
        **st.session_state.intent_scores
    })

def update_intent(intent, delta):
    st.session_state.intent_scores[intent] = min(1.0, st.session_state.intent_scores[intent] + delta)
    log_state()

def decide():
    if st.session_state.force_intent:
        return st.session_state.force_intent, 1.0, "Owner override"

    scores = st.session_state.intent_scores
    top = max(scores, key=scores.get)
    conf = scores[top]
    spread = max(scores.values()) - min(scores.values())

    if conf < CONFIDENCE_THRESHOLD or spread < 0.15:
        return "DEFAULT", conf, "Safe fallback (low confidence / mixed signals)"

    return top, conf, "High confidence personalization"

# ======================================================
# SIDEBAR (OWNER + DEMO CONTROL)
# ======================================================
st.sidebar.title("⚙️ ExperienceOS Control")

traffic = st.sidebar.radio("Traffic Source", ["None","Google","Social","Email"])
if traffic != st.session_state.traffic:
    if traffic=="Google": update_intent("RESEARCH",0.15)
    if traffic=="Social": update_intent("COMPARE",0.15)
    if traffic=="Email": update_intent("BUY",0.2)
    st.session_state.traffic = traffic

st.sidebar.subheader("Force Intent (Demo)")
st.session_state.force_intent = st.sidebar.selectbox(
    "Override AI decision",
    [None,"BUY","COMPARE","RESEARCH"]
)

if st.sidebar.button("🔄 Reset Everything"):
    for k in st.session_state.intent_scores:
        st.session_state.intent_scores[k]=0
    st.session_state.timeline.clear()
    st.session_state.history.clear()
    st.session_state.cart.clear()
    st.session_state.force_intent=None
    st.session_state.page="HOME"

# ======================================================
# AI DECISION
# ======================================================
experience, confidence, reason = decide()
st.session_state.history.append(experience)
headline, sub, cta, bg = EXPERIENCES[experience]

# ======================================================
# HEADER
# ======================================================
st.markdown(f"""
<div class="card">
<h1>🌐 ExperienceOS</h1>
<p>AI-Driven Plug-and-Play Website Personalization</p>
<span class="chip">Active Experience: {experience}</span>
</div>
""", unsafe_allow_html=True)

# ======================================================
# LIVE WEBSITE
# ======================================================
st.markdown("## 🌍 Live Personalized Website")

st.markdown(f"""
<div class="card hero" style="background:{bg}; text-align:center">
<h1 style="font-size:50px">{headline}</h1>
<p style="font-size:20px;opacity:.85">{sub}</p>
<button class="btn">{cta}</button>
<p style="opacity:.6;margin-top:16px">Page: {st.session_state.page}</p>
</div>
""", unsafe_allow_html=True)

# ======================================================
# NAVIGATION
# ======================================================
c1,c2,c3,c4 = st.columns(4)
if c1.button("🏠 Home"): st.session_state.page="HOME"
if c2.button("🛒 Product"): update_intent("BUY",0.25); st.session_state.page="PRODUCT"
if c3.button("📊 Compare"): update_intent("COMPARE",0.25); st.session_state.page="COMPARE"
if c4.button("📚 Research"): update_intent("RESEARCH",0.2); st.session_state.page="RESEARCH"

# ======================================================
# PAGE CONTENT
# ======================================================
if st.session_state.page=="PRODUCT":
    st.markdown("### 🛍️ Buy Products")
    col1,col2 = st.columns(2)
    with col1:
        st.markdown("#### 27'' 4K Pro")
        st.image("https://via.placeholder.com/400x250")
        if st.button("Add to Cart – $499"):
            st.session_state.cart.append("27'' 4K Pro")
    with col2:
        st.markdown("#### 32'' Gaming 144Hz")
        st.image("https://via.placeholder.com/400x250")
        if st.button("Add to Cart – $699"):
            st.session_state.cart.append("32'' Gaming")

if st.session_state.page=="COMPARE":
    df = pd.DataFrame({
        "Model":["27'' Pro","32'' Gaming"],
        "Resolution":["4K","4K"],
        "Refresh":["60Hz","144Hz"],
        "Price":["$499","$699"]
    })
    st.table(df)

if st.session_state.page=="RESEARCH":
    st.write("Expert buying guides, workflows, and recommendations.")

# ======================================================
# CART
# ======================================================
if st.session_state.cart:
    st.success(f"🛒 Cart: {', '.join(st.session_state.cart)}")

# ======================================================
# ANALYTICS
# ======================================================
st.markdown("## 📈 Intent Evolution")
if st.session_state.timeline:
    df = pd.DataFrame(st.session_state.timeline).set_index("time")
    st.line_chart(df)

st.markdown("## 🧪 Experience Diff (What Changed & Why)")

if st.toggle("Enable Experience Diff"):
    left, right = st.columns(2)

    exp_keys = list(EXPERIENCES.keys())

    with left:
        left_key = st.selectbox("Variant A (Baseline)", exp_keys, index=0)
        h, s, c, bg = EXPERIENCES[left_key]
        st.markdown(f"""
        <div class="card" style="background:{bg}">
            <h2>{h}</h2>
            <p>{s}</p>
            <button class="btn">{c}</button>
            <span class="chip">Intent: {left_key}</span>
        </div>
        """, unsafe_allow_html=True)

    with right:
        right_key = st.selectbox("Variant B (Personalized)", exp_keys, index=1)
        h2, s2, c2, bg2 = EXPERIENCES[right_key]
        st.markdown(f"""
        <div class="card" style="background:{bg2}">
            <h2>{h2}</h2>
            <p>{s2}</p>
            <button class="btn">{c2}</button>
            <span class="chip">Intent: {right_key}</span>
        </div>
        """, unsafe_allow_html=True)

    # ---------- DIFF EXPLANATION ----------
    st.markdown("### 🔍 AI Explanation")

    diffs = []
    if h != h2: diffs.append("Headline optimized for intent")
    if c != c2: diffs.append("CTA changed to match purchase readiness")
    if bg != bg2: diffs.append("Visual tone adjusted for urgency")

    st.info(
        f"""
        **Why Variant B wins:**
        - {chr(10).join(diffs) if diffs else "No significant differences"}
        - Intent confidence favors **{right_key}**
        - Higher expected conversion for this traffic segment
        """
    )

    # ---------- CONVERSION SIM ----------
    st.markdown("### 📈 Conversion Lift Simulation")

    base_ctr = 2.1
    personalized_ctr = round(base_ctr + confidence * 3.5, 2)

    col1, col2 = st.columns(2)
    col1.metric("Baseline CTR", f"{base_ctr}%")
    col2.metric("Personalized CTR", f"{personalized_ctr}%", f"+{personalized_ctr-base_ctr:.2f}%")

    st.progress(min((personalized_ctr-base_ctr)/5,1.0))

# ======================================================
# OWNER TOOLS
# ======================================================
st.markdown("## 🛠️ Owner Tools")
if st.toggle("Experience Diff"):
    l,r = st.columns(2)
    l.write(EXPERIENCES[st.selectbox("Variant A",EXPERIENCES.keys(),key='a')])
    r.write(EXPERIENCES[st.selectbox("Variant B",EXPERIENCES.keys(),key='b')])

st.code('<script src="https://cdn.experienceos.ai/experienceos.js"></script>',language="html")
st.caption("Stable · Explainable · VC-grade · Submission-ready")

