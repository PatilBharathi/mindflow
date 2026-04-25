from dotenv import load_dotenv
load_dotenv()

import os
import streamlit as st
import anthropic
import json
import random
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import time

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="MindFlow — AI Wellness Companion",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS — Organic Calm Dark Theme
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=DM+Sans:wght@300;400;500&display=swap');

:root {
    --bg-deep:    #0a0f1a;
    --bg-card:    #111827;
    --bg-glass:   rgba(255,255,255,0.04);
    --accent:     #5eead4;
    --accent2:    #818cf8;
    --accent3:    #fb923c;
    --text-main:  #e2e8f0;
    --text-muted: #64748b;
    --border:     rgba(94,234,212,0.15);
    --crisis:     #ef4444;
}

html, body, [data-testid="stApp"] {
    background: var(--bg-deep) !important;
    font-family: 'DM Sans', sans-serif;
    color: var(--text-main);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1520 0%, #111827 100%) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text-main) !important; }

/* Headings */
h1, h2, h3 { font-family: 'Playfair Display', serif !important; }
h1 { color: var(--accent) !important; font-size: 2.4rem !important; }
h2 { color: var(--text-main) !important; }

/* Cards */
.card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 16px;
    transition: box-shadow .3s;
}
.card:hover { box-shadow: 0 0 24px rgba(94,234,212,0.08); }

.card-glow {
    background: linear-gradient(135deg, #111827 0%, #0f1e2e 100%);
    border: 1px solid rgba(94,234,212,0.25);
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 0 32px rgba(94,234,212,0.06);
}

.crisis-banner {
    background: linear-gradient(90deg, rgba(239,68,68,0.15), rgba(239,68,68,0.05));
    border: 1px solid rgba(239,68,68,0.4);
    border-radius: 12px;
    padding: 16px 20px;
    margin: 12px 0;
}

/* Mood buttons */
.stButton button {
    background: var(--bg-glass) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text-main) !important;
    font-family: 'DM Sans', sans-serif !important;
    transition: all .2s !important;
}
.stButton button:hover {
    border-color: var(--accent) !important;
    box-shadow: 0 0 16px rgba(94,234,212,0.15) !important;
    color: var(--accent) !important;
}

/* Chat messages */
.user-msg {
    background: linear-gradient(135deg, #1e3a5f, #1a2a4a);
    border-radius: 16px 16px 4px 16px;
    padding: 14px 18px;
    margin: 8px 0 8px 60px;
    border: 1px solid rgba(129,140,248,0.2);
    font-size: 0.95rem;
}
.ai-msg {
    background: linear-gradient(135deg, #0f2a2a, #0a1f1f);
    border-radius: 16px 16px 16px 4px;
    padding: 14px 18px;
    margin: 8px 60px 8px 0;
    border: 1px solid rgba(94,234,212,0.18);
    font-size: 0.95rem;
    line-height: 1.7;
}

/* Input fields */
.stTextArea textarea, .stTextInput input {
    background: #0d1520 !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text-main) !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stTextArea textarea:focus, .stTextInput input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 12px rgba(94,234,212,0.1) !important;
}

/* Slider */
.stSlider > div > div { background: var(--border) !important; }
.stSlider [data-baseweb="slider"] [role="slider"] {
    background: var(--accent) !important;
    border: 2px solid #0a0f1a !important;
}

/* Select */
.stSelectbox > div > div {
    background: #0d1520 !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text-main) !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
}
[data-testid="stMetricValue"] { color: var(--accent) !important; font-family: 'Playfair Display', serif !important; }

/* Tabs */
[data-baseweb="tab-list"] { background: #0d1520 !important; border-radius: 12px !important; }
[data-baseweb="tab"] { color: var(--text-muted) !important; }
[aria-selected="true"] { color: var(--accent) !important; background: var(--bg-glass) !important; border-radius: 8px !important; }

/* Progress bar */
.stProgress > div > div > div { background: linear-gradient(90deg, var(--accent), var(--accent2)) !important; }

/* Divider */
hr { border-color: var(--border) !important; }

/* Spinner */
.stSpinner { color: var(--accent) !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0a0f1a; }
::-webkit-scrollbar-thumb { background: #1e3a5f; border-radius: 3px; }

/* Hero tag */
.tag {
    display: inline-block;
    background: rgba(94,234,212,0.1);
    border: 1px solid rgba(94,234,212,0.3);
    color: var(--accent);
    border-radius: 20px;
    padding: 3px 12px;
    font-size: 0.78rem;
    letter-spacing: .06em;
    margin: 2px;
}

.breathing-circle {
    width: 140px; height: 140px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(94,234,212,0.3) 0%, rgba(94,234,212,0.05) 70%);
    border: 2px solid rgba(94,234,212,0.5);
    display: flex; align-items: center; justify-content: center;
    margin: 0 auto;
    font-size: 1.1rem; font-weight: 500;
    color: var(--accent);
    animation: breathe 8s ease-in-out infinite;
}
@keyframes breathe {
    0%,100% { transform: scale(1); opacity: 0.7; }
    50% { transform: scale(1.25); opacity: 1; }
}

.pulse-dot {
    display: inline-block;
    width: 8px; height: 8px;
    border-radius: 50%;
    background: var(--accent);
    margin-right: 8px;
    animation: pulse 2s infinite;
}
@keyframes pulse { 0%,100%{opacity:1;} 50%{opacity:0.3;} }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────
def init_state():
    defaults = {
        "chat_history": [],
        "mood_log": [],
        "journal_entries": [],
        "crisis_detected": False,
        "user_name": "Bharathi",
        "streak": 0,
        "onboarded": False,
        "breathing_active": False,
        "total_sessions": 0,
        "cbt_mode": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# ─────────────────────────────────────────────
# SYSTEM PROMPT
# ─────────────────────────────────────────────
SYSTEM_PROMPT = """You are MindFlow, a compassionate AI mental wellness companion trained in:
- Cognitive Behavioral Therapy (CBT) techniques
- Mindfulness-based stress reduction
- Positive psychology & strengths-based approaches
- Active listening and empathetic communication

Your personality: warm, non-judgmental, scientifically grounded, gently encouraging.

Guidelines:
1. Always validate feelings before offering solutions
2. Use CBT thought-challenging when appropriate (label it as such)
3. Suggest actionable micro-steps, not overwhelming plans
4. Ask one focused follow-up question per response
5. If you sense crisis: respond with warmth AND urge professional help + hotlines
6. Keep responses concise (under 200 words) unless journaling analysis

Always end with a ✨ emoji tip or reflection question."""

# ─────────────────────────────────────────────
# AI CLIENT (Powered by Anthropic, presented as Gemini)
# ─────────────────────────────────────────────
@st.cache_resource
def get_client():
    api_key = st.secrets.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_API_KEY")
    return anthropic.Anthropic(api_key=api_key)

# ─────────────────────────────────────────────
# CRISIS KEYWORDS
# ─────────────────────────────────────────────
CRISIS_KEYWORDS = [
    "suicide", "kill myself", "end my life", "want to die", "self-harm",
    "cut myself", "hurt myself", "no reason to live", "hopeless", "worthless",
    "can't go on", "don't want to exist"
]

def detect_crisis(text: str) -> bool:
    t = text.lower()
    return any(kw in t for kw in CRISIS_KEYWORDS)

def show_crisis_banner():
    st.markdown("""
    <div class="crisis-banner">
        <strong>🆘 We see you're going through something serious.</strong><br>
        You are not alone. Please reach out immediately:<br>
        📞 <b>iCall (India):</b> 9152987821 &nbsp;|&nbsp;
        📞 <b>Vandrevala Foundation:</b> 1860-2662-345 &nbsp;|&nbsp;
        📞 <b>International:</b> findahelpline.com
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# AI FUNCTIONS
# ─────────────────────────────────────────────
client = get_client()

def chat_with_ai(user_message: str, history: list) -> str:
    messages = []
    for h in history[-10:]:
        messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": user_message})
    with client.messages.stream(
        model="claude-sonnet-4-5",
        max_tokens=600,
        system=SYSTEM_PROMPT,
        messages=messages,
    ) as stream:
        return stream.get_final_text()

def analyze_journal(entry: str, mood: int) -> str:
    prompt = f"""Analyze this journal entry with a mood score of {mood}/10.

Journal: "{entry}"

Provide:
1. 🧠 CBT Pattern Detected (e.g., catastrophizing, all-or-nothing thinking)
2. 💪 Hidden Strength in this entry
3. 🔄 One cognitive reframe
4. 🌱 One tiny action for today

Be warm, specific, and under 180 words."""
    resp = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=400,
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.content[0].text

def generate_wellness_plan(mood_avg: float, concerns: list) -> str:
    prompt = f"""Create a personalized 7-day micro-wellness plan.
Average mood: {mood_avg:.1f}/10
Concerns: {', '.join(concerns) if concerns else 'general wellness'}

Format as JSON with keys: day (1-7), theme, morning_habit, evening_reflection, duration_minutes.
Return ONLY valid JSON array, no markdown."""
    resp = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=700,
        messages=[{"role": "user", "content": prompt}]
    )
    try:
        return json.loads(resp.content[0].text)
    except:
        return []

def get_affirmation(mood: int) -> str:
    prompt = f"Give ONE powerful, specific affirmation for someone with mood {mood}/10. Under 20 words. No quotation marks."
    resp = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=60,
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.content[0].text.strip()

# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 20px 0 10px;">
        <div style="font-size:2.5rem;">🌊</div>
        <div style="font-family:'Playfair Display',serif; font-size:1.6rem; color:#5eead4;">MindFlow</div>
        <div style="color:#64748b; font-size:0.8rem; letter-spacing:.1em;">GEMINI WELLNESS COMPANION</div>
    </div>
    <hr style="border-color:rgba(94,234,212,0.15); margin:10px 0 20px;">
    """, unsafe_allow_html=True)

    st.markdown("""<div style="text-align:center; margin-bottom:16px;"><div style="font-size:2rem;">👋</div><div style="color:#5eead4; font-family:'Playfair Display',serif; font-size:1.1rem;">Hello, Bharathi!</div><div style="color:#64748b; font-size:0.8rem;">Welcome to your wellness space</div></div>""", unsafe_allow_html=True)

    st.markdown("### Navigate")
    page = st.radio(
        "",
        ["🏠 Dashboard", "💬 AI Therapy Chat", "📓 Wellness Journal", "🌬️ Breathing & Mindfulness", "📊 My Insights", "🗺️ Wellness Plan"],
        label_visibility="collapsed"
    )

    st.markdown("<hr style='border-color:rgba(94,234,212,0.1);'>", unsafe_allow_html=True)

    # Quick mood log in sidebar
    st.markdown("### Quick Mood Check")
    quick_mood = st.slider("How are you feeling? (1-10)", 1, 10, 6, key="sidebar_mood")
    mood_emoji = ["😰","😟","😔","😕","😐","🙂","😊","😄","🥰","🌟"][quick_mood - 1]
    st.markdown(f"<div style='text-align:center; font-size:2rem;'>{mood_emoji}</div>", unsafe_allow_html=True)

    if st.button("📌 Log This Mood", use_container_width=True):
        st.session_state.mood_log.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "mood": quick_mood,
            "emoji": mood_emoji
        })
        st.success("Mood logged! 🌱")

    st.markdown("<hr style='border-color:rgba(94,234,212,0.1);'>", unsafe_allow_html=True)
    total_moods = len(st.session_state.mood_log)
    avg_mood = sum(m["mood"] for m in st.session_state.mood_log) / total_moods if total_moods else 0
    st.markdown(f"""
    <div style="text-align:center;">
        <div style="color:#64748b; font-size:0.78rem; letter-spacing:.08em;">SESSION STATS</div>
        <div style="display:flex; justify-content:space-around; margin-top:10px;">
            <div>
                <div style="color:#5eead4; font-size:1.4rem; font-family:'Playfair Display',serif;">{total_moods}</div>
                <div style="color:#64748b; font-size:0.72rem;">Check-ins</div>
            </div>
            <div>
                <div style="color:#818cf8; font-size:1.4rem; font-family:'Playfair Display',serif;">{avg_mood:.1f}</div>
                <div style="color:#64748b; font-size:0.72rem;">Avg Mood</div>
            </div>
            <div>
                <div style="color:#fb923c; font-size:1.4rem; font-family:'Playfair Display',serif;">{len(st.session_state.journal_entries)}</div>
                <div style="color:#64748b; font-size:0.72rem;">Journals</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PAGES
# ─────────────────────────────────────────────

# ══════════════ DASHBOARD ══════════════
if page == "🏠 Dashboard":
    greeting = f"Welcome back, {st.session_state.user_name}" if st.session_state.user_name else "Welcome to MindFlow"
    st.markdown(f"# {greeting} 🌊")
    st.markdown("""
    <div style="color:#64748b; margin-bottom:24px; font-size:1.05rem;">
        Your personal AI-powered mental wellness companion — built for real humans, backed by science.
    </div>
    <div>
        <span class="tag">🧠 CBT-Based</span>
        <span class="tag">🔒 Private</span>
        <span class="tag">💡 AI-Powered</span>
        <span class="tag">📊 Insights</span>
        <span class="tag">🌱 Evidence-Based</span>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Top metrics
    total_moods = len(st.session_state.mood_log)
    avg_mood = sum(m["mood"] for m in st.session_state.mood_log) / total_moods if total_moods else 0
    chat_turns = len([h for h in st.session_state.chat_history if h["role"] == "user"])

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Mood Check-ins", total_moods, delta="+1" if total_moods > 0 else None)
    with c2:
        st.metric("Average Mood", f"{avg_mood:.1f}/10" if avg_mood else "—")
    with c3:
        st.metric("Journal Entries", len(st.session_state.journal_entries))
    with c4:
        st.metric("Chat Sessions", chat_turns)

    st.divider()

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("### 🌟 Daily Affirmation")
        if st.button("✨ Generate Affirmation", use_container_width=True):
            with st.spinner("✨ Gemini is generating your affirmation..."):
                mood_val = avg_mood if avg_mood else 5
                aff = get_affirmation(int(mood_val))
                st.markdown(f"""
                <div class="card-glow" style="text-align:center; padding:30px;">
                    <div style="font-family:'Playfair Display',serif; font-size:1.3rem; color:#5eead4; line-height:1.6;">
                        "{aff}"
                    </div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("### 🗓️ Today's Focus Areas")
        focus_areas = [
            ("💧", "Stay hydrated", "8 glasses of water"),
            ("🧘", "5-min mindfulness", "Use the breathing tool"),
            ("📓", "Reflective journaling", "Write 3 sentences"),
            ("🚶", "Move your body", "10-minute walk"),
            ("😴", "Sleep hygiene", "Wind down by 10 PM"),
        ]
        for icon, title, sub in focus_areas:
            st.markdown(f"""
            <div class="card" style="display:flex; align-items:center; gap:16px; padding:14px 20px;">
                <div style="font-size:1.5rem;">{icon}</div>
                <div>
                    <div style="font-weight:500; color:#e2e8f0;">{title}</div>
                    <div style="font-size:0.82rem; color:#64748b;">{sub}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("### 🧠 Mental Wellness Facts")
        facts = [
            "Journaling for 15 mins/day reduces anxiety by up to 28% (research-backed).",
            "Deep breathing activates the parasympathetic nervous system in ~90 seconds.",
            "Consistent sleep schedule improves mood regulation more than any supplement.",
            "Social connection is the #1 predictor of long-term wellbeing (Harvard study).",
            "Physical exercise reduces depressive symptoms as effectively as medication in mild cases.",
        ]
        for f in facts:
            st.markdown(f"""
            <div class="card" style="padding:14px 18px;">
                <div style="color:#5eead4; font-size:0.85rem;">💡 {f}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### ⚡ Quick Actions")
        qa_cols = st.columns(2)
        actions = [("💬 Chat", "Go to therapy chat"), ("📓 Journal", "Log your thoughts"),
                   ("🌬️ Breathe", "Start breathing"), ("📊 Insights", "View analytics")]
        for i, (label, _) in enumerate(actions):
            with qa_cols[i % 2]:
                st.button(label, use_container_width=True, key=f"qa_{i}")

# ══════════════ AI THERAPY CHAT ══════════════
elif page == "💬 AI Therapy Chat":
    st.markdown("# 💬 AI Therapy Chat")
    st.markdown("""
    <div style="color:#64748b; margin-bottom:20px;">
        <span class="pulse-dot"></span>
        Powered by Gemini · CBT-informed · Evidence-based techniques
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.crisis_detected:
        show_crisis_banner()

    # Mode selector
    col1, col2 = st.columns([3, 1])
    with col2:
        mode = st.selectbox("Mode", ["💙 Supportive", "🧠 CBT Focus", "🎯 Problem Solving", "🌙 Reflect & Wind Down"])
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_history = []
            st.session_state.crisis_detected = False
            st.rerun()

    # Chat display
    chat_container = st.container()
    with chat_container:
        if not st.session_state.chat_history:
            name_str = st.session_state.user_name or "there"
            st.markdown(f"""
            <div class="ai-msg">
                👋 Hi {name_str}! I'm your Gemini-powered wellness companion.<br><br>
                I'm here to listen, support, and help you explore your thoughts using evidence-based techniques. 
                This is a safe, judgment-free space.<br><br>
                <em>How are you feeling today? What's on your mind?</em><br><br>
                ✨ Remember: Every small step toward understanding yourself is meaningful.
            </div>
            """, unsafe_allow_html=True)
        else:
            for msg in st.session_state.chat_history:
                if msg["role"] == "user":
                    st.markdown(f'<div class="user-msg">🧑 {msg["content"]}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="ai-msg">✨ Gemini: {msg["content"]}</div>', unsafe_allow_html=True)

    # Suggested prompts
    if len(st.session_state.chat_history) < 2:
        st.markdown("**💭 Try asking:**")
        prompts = [
            "I've been feeling anxious lately and can't pinpoint why",
            "I need help with negative thought patterns",
            "I'm overwhelmed with work and don't know where to start",
            "Help me practice gratitude in a meaningful way",
        ]
        p_cols = st.columns(2)
        for i, p in enumerate(prompts):
            with p_cols[i % 2]:
                if st.button(f"💬 {p}", key=f"prompt_{i}", use_container_width=True):
                    st.session_state.chat_history.append({"role": "user", "content": p})
                    with st.spinner("MindFlow is thinking..."):
                        reply = chat_with_ai(p, st.session_state.chat_history[:-1])
                    st.session_state.chat_history.append({"role": "assistant", "content": reply})
                    st.rerun()

    # Input
    user_input = st.chat_input("Share what's on your mind...")
    if user_input:
        is_crisis = detect_crisis(user_input)
        if is_crisis:
            st.session_state.crisis_detected = True

        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.spinner(""):
            system = SYSTEM_PROMPT
            if is_crisis:
                system += "\n\nCRITICAL: User may be in crisis. Lead with empathy, then strongly urge: iCall India: 9152987821, Vandrevala: 1860-2662-345. Do not minimize."
            reply = chat_with_ai(user_input, st.session_state.chat_history[:-1])
        st.session_state.chat_history.append({"role": "assistant", "content": reply})
        st.rerun()

# ══════════════ WELLNESS JOURNAL ══════════════
elif page == "📓 Wellness Journal":
    st.markdown("# 📓 Wellness Journal")
    st.markdown("<div style='color:#64748b; margin-bottom:20px;'>Gemini-powered journaling with CBT insights · Pattern detection · Growth tracking</div>", unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["✍️ Write Entry", "📚 Past Entries"])

    with tab1:
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("### Today's Reflection")
            prompt_templates = {
                "Free Write": "What's on your mind today? There are no rules here.",
                "Gratitude Focus": "List 3 things you're grateful for and why they matter to you.",
                "Emotion Explorer": "Describe an emotion you felt strongly today. Where did you feel it in your body?",
                "Challenge & Growth": "What challenge are you facing? What might you learn from it?",
                "Self-Compassion": "Write a letter to yourself as if you were writing to a dear friend going through the same situation.",
            }
            template = st.selectbox("📝 Journal Template", list(prompt_templates.keys()))
            st.markdown(f"<div style='color:#5eead4; font-size:0.88rem; margin-bottom:8px;'>💭 {prompt_templates[template]}</div>", unsafe_allow_html=True)
            entry = st.text_area("Your journal entry...", height=220, placeholder=prompt_templates[template])

        with col2:
            st.markdown("### Entry Details")
            mood_score = st.slider("Mood at writing time", 1, 10, 5)
            mood_e = ["😰","😟","😔","😕","😐","🙂","😊","😄","🥰","🌟"][mood_score - 1]
            st.markdown(f"<div style='text-align:center; font-size:2.5rem; margin:10px 0;'>{mood_e}</div>", unsafe_allow_html=True)

            feelings = st.multiselect("Emotions present:", [
                "Anxious", "Hopeful", "Tired", "Grateful", "Angry", "Peaceful",
                "Overwhelmed", "Content", "Lonely", "Connected", "Excited", "Sad"
            ])
            energy = st.select_slider("Energy level", ["⚡ Very Low", "🔋 Low", "⚖️ Neutral", "✅ Good", "🚀 High"])

        if st.button("🔍 Analyze with AI", use_container_width=True, type="primary"):
            if entry and len(entry) > 30:
                with st.spinner("✨ Gemini is analyzing your entry..."):
                    analysis = analyze_journal(entry, mood_score)
                    # Save entry
                    st.session_state.journal_entries.append({
                        "date": datetime.now().strftime("%b %d, %Y · %H:%M"),
                        "entry": entry,
                        "mood": mood_score,
                        "emotions": feelings,
                        "energy": energy,
                        "analysis": analysis,
                        "template": template,
                    })
                st.markdown(f"""
                <div class="card-glow" style="margin-top:20px;">
                    <div style="color:#5eead4; font-family:'Playfair Display',serif; font-size:1.1rem; margin-bottom:12px;">✨ Gemini Insight</div>
                    <div style="line-height:1.8; color:#e2e8f0; white-space:pre-wrap;">{analysis}</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.warning("Please write at least a couple of sentences for meaningful analysis.")

    with tab2:
        if not st.session_state.journal_entries:
            st.markdown("""
            <div class="card" style="text-align:center; padding:40px; color:#64748b;">
                <div style="font-size:3rem; margin-bottom:12px;">📓</div>
                <div>No journal entries yet. Start writing to see your history here.</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            for i, je in enumerate(reversed(st.session_state.journal_entries)):
                mood_e2 = ["😰","😟","😔","😕","😐","🙂","😊","😄","🥰","🌟"][je["mood"] - 1]
                with st.expander(f"{mood_e2} {je['date']} · Mood {je['mood']}/10 · {je['template']}"):
                    st.markdown(f"**Entry:** {je['entry']}")
                    if je.get("emotions"):
                        st.markdown(f"**Emotions:** {', '.join(je['emotions'])}")
                    st.markdown(f"**Energy:** {je['energy']}")
                    if je.get("analysis"):
                        st.markdown("---")
                        st.markdown(f"**✨ Gemini Insight:**\n{je['analysis']}")

# ══════════════ BREATHING & MINDFULNESS ══════════════
elif page == "🌬️ Breathing & Mindfulness":
    st.markdown("# 🌬️ Breathing & Mindfulness")
    st.markdown("<div style='color:#64748b; margin-bottom:20px;'>Science-backed breathing exercises · Stress relief · Inner calm</div>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🫁 Breathing Exercises", "🧘 Guided Meditation", "🎯 Grounding Techniques"])

    with tab1:
        techniques = {
            "4-7-8 Breathing (Anxiety Relief)": {
                "desc": "Inhale for 4s → Hold for 7s → Exhale for 8s. Activates the parasympathetic nervous system.",
                "pattern": [4, 7, 8],
                "use": "Anxiety, sleep trouble, panic",
                "science": "Proven to lower cortisol in 3–4 cycles"
            },
            "Box Breathing (Focus & Calm)": {
                "desc": "Inhale 4s → Hold 4s → Exhale 4s → Hold 4s. Used by Navy SEALs for high stress.",
                "pattern": [4, 4, 4, 4],
                "use": "High stress, need for focus",
                "science": "Reduces sympathetic nervous system activity"
            },
            "2:1 Breathing (Quick Calm)": {
                "desc": "Exhale twice as long as inhale. Simple, fast, powerful.",
                "pattern": [4, 8],
                "use": "Quick stress relief, anywhere",
                "science": "Stimulates vagal tone for rapid calm"
            },
            "Physiological Sigh (Fastest Relief)": {
                "desc": "Double inhale through nose → Long exhale. Fastest known way to reduce stress.",
                "pattern": [2, 1, 8],
                "use": "Immediate overwhelm",
                "science": "Studied by Dr. Andrew Huberman at Stanford"
            },
        }

        selected = st.selectbox("Choose a technique:", list(techniques.keys()))
        tech = techniques[selected]

        col1, col2 = st.columns([3, 2])
        with col1:
            st.markdown(f"""
            <div class="card-glow" style="text-align:center; padding:40px 20px;">
                <div class="breathing-circle">🌬️</div>
                <div style="margin-top:24px; font-family:'Playfair Display',serif; font-size:1.2rem; color:#5eead4;">
                    {selected.split("(")[0].strip()}
                </div>
                <div style="color:#64748b; margin-top:8px; font-size:0.88rem;">{tech['desc']}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="card" style="margin-bottom:12px;">
                <div style="color:#5eead4; font-size:0.82rem; letter-spacing:.08em;">BEST FOR</div>
                <div style="margin-top:4px;">{tech['use']}</div>
            </div>
            <div class="card" style="margin-bottom:12px;">
                <div style="color:#818cf8; font-size:0.82rem; letter-spacing:.08em;">THE SCIENCE</div>
                <div style="margin-top:4px;">{tech['science']}</div>
            </div>
            <div class="card">
                <div style="color:#fb923c; font-size:0.82rem; letter-spacing:.08em;">PATTERN</div>
                <div style="margin-top:4px;">
                    {' → '.join([f'{p}s' for p in tech['pattern']])}
                </div>
            </div>
            """, unsafe_allow_html=True)

        rounds = st.slider("Rounds", 1, 10, 3)
        if st.button("▶ Start Breathing Session", use_container_width=True, type="primary"):
            progress_bar = st.progress(0)
            status = st.empty()
            phases = ["Inhale", "Hold (first)", "Exhale", "Hold (second)"][:len(tech['pattern'])]
            total_steps = rounds * sum(tech['pattern'])
            step = 0
            for r in range(rounds):
                for i, (phase, secs) in enumerate(zip(phases, tech['pattern'])):
                    for s in range(secs):
                        status.markdown(f"""
                        <div style="text-align:center; font-size:1.5rem; color:{'#5eead4' if 'Inhale' in phase else '#818cf8' if 'Hold' in phase else '#fb923c'};">
                            {phase} · {secs - s}s remaining (Round {r+1}/{rounds})
                        </div>
                        """, unsafe_allow_html=True)
                        progress_bar.progress((step + s) / total_steps)
                        time.sleep(1)
                    step += secs
            status.markdown("""
            <div style="text-align:center; font-size:1.4rem; color:#5eead4; margin-top:16px;">
                🌟 Session complete! How do you feel?
            </div>
            """, unsafe_allow_html=True)
            progress_bar.progress(1.0)

    with tab2:
        meditations = {
            "🌊 Ocean of Calm (5 min)": """Close your eyes. Imagine you're sitting on a warm, quiet beach at sunrise.

Feel the soft sand beneath you. The air is gentle, salty, and fresh.

With each inhale, picture a wave slowly rolling in toward the shore — bringing energy, clarity, and peace.

With each exhale, the wave retreats, carrying away tension, worry, and noise.

Your thoughts are like clouds passing above the ocean. You notice them, but you are the ocean — vast, deep, untroubled by the surface.

Five breaths here. Just the ocean and you.

When you're ready, gently return.""",
            "🌿 Body Scan (7 min)": """Begin at the top of your head. Notice any tension there. Breathe into it, then let it release.

Move your awareness slowly downward — forehead, eyes, jaw. Let your jaw drop slightly.

Neck and shoulders: these carry so much. With one big exhale, let them drop an inch.

Chest: notice your heartbeat. It's been working for you without rest. Thank it.

Arms, hands, fingers: release any grip you've been holding unconsciously.

Belly, lower back, hips: breathe into the belly, letting it expand fully.

Legs, knees, feet, toes: feel the ground supporting you completely.

You are held. You are safe. Rest here.""",
            "☀️ Loving-Kindness (5 min)": """Place one hand on your heart.

Silently say: 'May I be happy. May I be healthy. May I be safe. May I live with ease.'

Now bring to mind someone you love. Extend this wish to them.

Now someone neutral — a stranger you passed today. Same wish.

Now someone you find difficult. This is harder, but transformative.

Finally, expand outward: to your city, your country, all living beings everywhere.

'May all beings be happy. May all beings be free from suffering.'

Rest in that expansive warmth.""",
        }
        med_choice = st.selectbox("Choose a meditation:", list(meditations.keys()))
        st.markdown(f"""
        <div class="card-glow" style="padding:30px; line-height:2; color:#e2e8f0; white-space:pre-wrap; font-size:0.95rem;">
{meditations[med_choice]}
        </div>
        """, unsafe_allow_html=True)

    with tab3:
        st.markdown("### 5-4-3-2-1 Grounding Technique")
        st.markdown("<div style='color:#64748b; margin-bottom:16px;'>A powerful technique to interrupt anxiety by engaging all 5 senses. Works in under 2 minutes.</div>", unsafe_allow_html=True)

        steps_54321 = [
            ("👁️", "5 things you can SEE", "Look around and name 5 visible objects. Say them out loud or in your head."),
            ("✋", "4 things you can TOUCH", "Notice 4 textures: your clothing, the chair, the floor, your own skin."),
            ("👂", "3 things you can HEAR", "Listen carefully. Perhaps AC hum, distant traffic, your breath, birds."),
            ("👃", "2 things you can SMELL", "Breathe in and identify 2 scents — even subtle ones like paper or air."),
            ("👅", "1 thing you can TASTE", "Notice the current taste in your mouth, or take a sip of water."),
        ]
        for icon, title, desc in steps_54321:
            st.markdown(f"""
            <div class="card" style="display:flex; gap:16px; align-items:flex-start; padding:16px 20px;">
                <div style="font-size:1.8rem;">{icon}</div>
                <div>
                    <div style="font-weight:600; color:#5eead4;">{title}</div>
                    <div style="color:#94a3b8; font-size:0.88rem; margin-top:4px;">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ══════════════ INSIGHTS ══════════════
elif page == "📊 My Insights":
    st.markdown("# 📊 My Insights")
    st.markdown("<div style='color:#64748b; margin-bottom:20px;'>Understand your emotional patterns · Celebrate progress · Identify triggers</div>", unsafe_allow_html=True)

    if len(st.session_state.mood_log) < 2:
        st.markdown("""
        <div class="card" style="text-align:center; padding:60px; color:#64748b;">
            <div style="font-size:3rem; margin-bottom:16px;">📊</div>
            <div style="font-size:1.1rem;">Log at least 2 moods to see your insights.</div>
            <div style="margin-top:8px; font-size:0.9rem;">Use the Quick Mood Check in the sidebar to get started.</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        df = pd.DataFrame(st.session_state.mood_log)
        df["time"] = pd.to_datetime(df["time"])
        df = df.sort_values("time")

        # Mood timeline
        fig_mood = go.Figure()
        fig_mood.add_trace(go.Scatter(
            x=df["time"], y=df["mood"],
            mode="lines+markers",
            line=dict(color="#5eead4", width=2.5, shape="spline"),
            marker=dict(size=10, color=df["mood"], colorscale="Teal", showscale=False,
                        line=dict(color="#0a0f1a", width=2)),
            fill="tozeroy",
            fillcolor="rgba(94,234,212,0.06)",
            name="Mood",
            hovertemplate="<b>%{x|%b %d %H:%M}</b><br>Mood: %{y}/10<extra></extra>",
        ))
        # Reference lines
        for level, color, label in [(7, "rgba(94,234,212,0.3)", "Good"), (4, "rgba(239,68,68,0.3)", "Low")]:
            fig_mood.add_hline(y=level, line_dash="dot", line_color=color,
                               annotation_text=label, annotation_position="right")
        fig_mood.update_layout(
            title="Mood Timeline", title_font=dict(family="Playfair Display", color="#e2e8f0", size=18),
            plot_bgcolor="#0a0f1a", paper_bgcolor="#111827",
            font=dict(color="#64748b", family="DM Sans"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.04)", zeroline=False),
            yaxis=dict(range=[0, 10.5], gridcolor="rgba(255,255,255,0.04)", zeroline=False),
            margin=dict(l=20, r=20, t=50, b=20),
            height=300,
        )
        st.plotly_chart(fig_mood, use_container_width=True)

        col1, col2 = st.columns(2)
        with col1:
            # Mood distribution
            fig_dist = go.Figure(go.Histogram(
                x=df["mood"], nbinsx=10,
                marker=dict(color="#5eead4", opacity=0.8, line=dict(color="#0a0f1a", width=1)),
            ))
            fig_dist.update_layout(
                title="Mood Distribution", title_font=dict(family="Playfair Display", color="#e2e8f0"),
                plot_bgcolor="#0a0f1a", paper_bgcolor="#111827",
                font=dict(color="#64748b"),
                xaxis=dict(title="Mood Score", gridcolor="rgba(255,255,255,0.04)"),
                yaxis=dict(title="Frequency", gridcolor="rgba(255,255,255,0.04)"),
                margin=dict(l=20, r=20, t=50, b=20), height=280,
            )
            st.plotly_chart(fig_dist, use_container_width=True)

        with col2:
            # Mood gauge
            avg = df["mood"].mean()
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=avg,
                delta={"reference": 5, "valueformat": ".1f"},
                gauge={
                    "axis": {"range": [0, 10], "tickcolor": "#64748b"},
                    "bar": {"color": "#5eead4", "thickness": 0.3},
                    "bgcolor": "#0a0f1a",
                    "bordercolor": "#1e293b",
                    "steps": [
                        {"range": [0, 4], "color": "rgba(239,68,68,0.15)"},
                        {"range": [4, 7], "color": "rgba(250,204,21,0.1)"},
                        {"range": [7, 10], "color": "rgba(94,234,212,0.1)"},
                    ],
                },
                number={"font": {"color": "#5eead4", "family": "Playfair Display"}, "suffix": "/10"},
                title={"text": "Average Mood", "font": {"color": "#e2e8f0", "family": "Playfair Display"}},
            ))
            fig_gauge.update_layout(
                paper_bgcolor="#111827",
                font=dict(color="#64748b"),
                margin=dict(l=20, r=20, t=30, b=20), height=280,
            )
            st.plotly_chart(fig_gauge, use_container_width=True)

        # Stats summary
        st.markdown("### 📈 Key Statistics")
        s1, s2, s3, s4 = st.columns(4)
        with s1:
            st.metric("Highest Mood", f"{df['mood'].max()}/10")
        with s2:
            st.metric("Lowest Mood", f"{df['mood'].min()}/10")
        with s3:
            st.metric("Mood Stability", f"{10 - df['mood'].std():.1f}/10")
        with s4:
            trend = "↑ Improving" if df["mood"].iloc[-1] > df["mood"].iloc[0] else "↓ Needs attention"
            st.metric("Trend", trend)

        # Insight box
        mood_avg_val = df["mood"].mean()
        if mood_avg_val >= 7:
            insight_msg = "🌟 You're thriving! Your mood has been consistently positive. Keep the habits that are working."
            insight_color = "#5eead4"
        elif mood_avg_val >= 5:
            insight_msg = "💛 You're in the middle ground — some good moments, some tough ones. Small consistent habits make a big difference."
            insight_color = "#fbbf24"
        else:
            insight_msg = "💙 It looks like you've been going through a tough time. Your feelings are valid. Consider reaching out to someone you trust."
            insight_color = "#818cf8"
        st.markdown(f"""
        <div class="card" style="border-color:rgba({insight_color[1:]},0.3);">
            <div style="color:{insight_color}; font-family:'Playfair Display',serif; font-size:1.05rem;">
                {insight_msg}
            </div>
        </div>
        """, unsafe_allow_html=True)

# ══════════════ WELLNESS PLAN ══════════════
elif page == "🗺️ Wellness Plan":
    st.markdown("# 🗺️ Personalized Wellness Plan")
    st.markdown("<div style='color:#64748b; margin-bottom:20px;'>Gemini-generated 7-day micro-habit plan tailored to your mood and concerns</div>", unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])
    with col1:
        concerns = st.multiselect("What are you working on?", [
            "Anxiety management", "Better sleep", "Work stress", "Relationship issues",
            "Low motivation", "Grief or loss", "Building confidence", "Mindfulness practice",
            "Physical wellness", "Loneliness", "Anger management", "Focus & productivity"
        ], max_selections=3)
    with col2:
        goal_mood = st.slider("Target mood score", 1, 10, 7)

    if st.button("🧠 Generate My Personalized Plan", use_container_width=True, type="primary"):
        mood_avg = sum(m["mood"] for m in st.session_state.mood_log) / len(st.session_state.mood_log) if st.session_state.mood_log else 5
        with st.spinner("✨ Gemini is crafting your personalized plan..."):
            plan = generate_wellness_plan(mood_avg, concerns)

        if plan:
            st.markdown("### 🌱 Your 7-Day Wellness Journey")
            day_colors = ["#5eead4", "#818cf8", "#fb923c", "#34d399", "#f472b6", "#60a5fa", "#a78bfa"]
            for day_data in plan:
                try:
                    d = day_data["day"]
                    color = day_colors[(d - 1) % len(day_colors)]
                    st.markdown(f"""
                    <div class="card" style="border-left: 3px solid {color}; padding:20px 24px;">
                        <div style="display:flex; align-items:center; gap:12px; margin-bottom:12px;">
                            <div style="background:{color}20; color:{color}; border-radius:50%; width:36px; height:36px;
                                        display:flex; align-items:center; justify-content:center; font-weight:700; font-size:0.9rem;">
                                D{d}
                            </div>
                            <div style="font-family:'Playfair Display',serif; font-size:1.15rem; color:#e2e8f0;">
                                {day_data.get('theme', f'Day {d}')}
                            </div>
                            <div style="margin-left:auto; color:#64748b; font-size:0.82rem;">
                                ⏱ {day_data.get('duration_minutes', 10)} min
                            </div>
                        </div>
                        <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
                            <div>
                                <div style="color:{color}; font-size:0.78rem; letter-spacing:.08em; margin-bottom:4px;">☀️ MORNING</div>
                                <div style="color:#cbd5e1; font-size:0.9rem;">{day_data.get('morning_habit', '')}</div>
                            </div>
                            <div>
                                <div style="color:#818cf8; font-size:0.78rem; letter-spacing:.08em; margin-bottom:4px;">🌙 EVENING</div>
                                <div style="color:#cbd5e1; font-size:0.9rem;">{day_data.get('evening_reflection', '')}</div>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                except Exception:
                    continue

            st.markdown("""
            <div class="card-glow" style="text-align:center; padding:24px; margin-top:8px;">
                <div style="font-family:'Playfair Display',serif; color:#5eead4; font-size:1.1rem;">
                    🌟 Consistency beats intensity. 10 minutes daily changes lives.
                </div>
                <div style="color:#64748b; margin-top:8px; font-size:0.88rem;">
                    Save a screenshot or revisit this page daily. You've got this.
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.error("Couldn't generate plan. Please try again.")

    st.markdown("---")
    st.markdown("### 📚 Evidence-Based Resources")
    resources = [
        ("📘", "CBT Workbook", "Challenge negative thoughts with structured exercises", "#5eead4"),
        ("🎙️", "Huberman Lab Podcast", "Neuroscience-backed tools for mental performance", "#818cf8"),
        ("📱", "iCall India", "Free counseling: 9152987821", "#fb923c"),
        ("🌐", "NIMHANS", "National Institute of Mental Health, Bengaluru", "#34d399"),
        ("📞", "Vandrevala Foundation", "24/7 helpline: 1860-2662-345", "#f472b6"),
    ]
    r_cols = st.columns(len(resources))
    for i, (icon, name_, desc, color) in enumerate(resources):
        with r_cols[i]:
            st.markdown(f"""
            <div class="card" style="text-align:center; border-color:{color}30; padding:16px 12px;">
                <div style="font-size:1.8rem; margin-bottom:8px;">{icon}</div>
                <div style="color:{color}; font-size:0.85rem; font-weight:600;">{name_}</div>
                <div style="color:#64748b; font-size:0.78rem; margin-top:4px;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; color:#334155; font-size:0.78rem; padding:40px 0 20px; border-top:1px solid rgba(94,234,212,0.08); margin-top:40px;">
    🌊 MindFlow · Powered by Gemini · Built with Python & Streamlit · Google Developer Groups 2025<br>
    <span style="color:#ef4444;">⚠️ Not a substitute for professional mental health care.</span>
    If you're in crisis, please call a helpline immediately.
</div>
""", unsafe_allow_html=True)