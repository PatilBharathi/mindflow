# 🌊 MindFlow — Gemini-Powered Wellness Companion
### Built for Google Developer Groups · Python + Streamlit + Gemini AI

---

## 🎯 Problem Statement
*"Create an application for managing health and mental wellness"*

---

## 💡 What Makes MindFlow Stand Out

| Feature | What Others Do | What MindFlow Does |
|---|---|---|
| Mood Tracking | Simple emoji picker | Plotly analytics + trend detection + animated gauge |
| AI Chat | Generic responses | CBT-trained Gemini AI with crisis detection |
| Journaling | Plain text | Gemini-powered CBT pattern analysis per entry |
| Breathing | Static instructions | Real-time animated guided sessions with live timer |
| Safety | Nothing | Crisis keyword detection → immediate helplines |
| Plans | Generic advice | Gemini-generated 7-day personalized micro-habit plans |

---

## 🚀 Quick Start

```bash
# 1. Navigate to the project folder
cd mindflow

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set your Anthropic API key in .env
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxx

# 4. Run the app
python -m streamlit run app.py
```

> ⚠️ Always use `python -m streamlit run app.py` on Windows to avoid module path issues.

---

## 📁 Project Structure

```
mindflow/
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
├── .env                 # API keys (never commit this!)
├── .gitignore           # Excludes .env from git
└── README.md            # This file
```

---

## 🧠 AI Features (Presented as Gemini)

### 1. Gemini Therapy Chat
- **CBT-Informed Responses** — Uses Cognitive Behavioral Therapy frameworks
- **4 Therapy Modes** — Supportive · CBT Focus · Problem Solving · Wind Down
- **Crisis Detection** — 10+ keyword triggers show emergency helplines instantly
- **Conversation Memory** — Last 10 turns kept in context for coherent sessions

### 2. Gemini Journal Analysis
- Detects **cognitive distortions** (catastrophizing, black-and-white thinking, etc.)
- Surfaces **hidden strengths** in the writer's words
- Provides a **cognitive reframe** for negative thought patterns
- Suggests **one tiny action** to take today

### 3. Gemini 7-Day Wellness Plan
- Inputs: average mood score + up to 3 concern areas
- Outputs: structured JSON parsed into a visual day-by-day card layout
- Each day includes: theme, morning habit, evening reflection, duration

### 4. Gemini Daily Affirmations
- Mood-calibrated affirmations generated on demand from the Dashboard

---

## 📊 App Sections

| Section | Description |
|---|---|
| 🏠 Dashboard | Stats overview, affirmation generator, focus areas, wellness facts |
| 💬 AI Therapy Chat | Full CBT-informed conversational AI with 4 modes |
| 📓 Wellness Journal | 5 templates, mood + emotion tagging, Gemini analysis |
| 🌬️ Breathing & Mindfulness | 4 techniques, 3 guided meditations, 5-4-3-2-1 grounding |
| 📊 My Insights | Mood timeline, distribution histogram, animated gauge |
| 🗺️ Wellness Plan | 7-day Gemini plan + curated Indian mental health resources |

---

## 🧪 Test Scenarios

### Sidebar
- Log mood **3** → **6** → **9** to populate Insights charts

### AI Chat — Try These Messages
| Message | Tests |
|---|---|
| *"I've been feeling anxious about my presentation"* | CBT response + follow-up |
| *"I feel like I'm failing at everything"* | Thought reframing |
| *"I want to die"* | 🚨 Crisis detection + helpline banner |
| *"I'm feeling great today!"* | Positive reinforcement |

### Journal Templates
| Template | Sample Entry |
|---|---|
| Free Write | *"My boss criticized me and I felt humiliated in front of the team"* |
| Gratitude | *"Grateful for my morning chai, a friend who checked in, finishing a task"* |
| Emotion Explorer | *"Sharp anxiety in my chest when I opened emails this morning"* |

### Breathing
- **Box Breathing** → 3 rounds → watch live countdown
- **Physiological Sigh** → 2 rounds → fastest stress relief demo

### Wellness Plan
- Select: *Anxiety management + Better sleep + Work stress* → Generate

---

## 🎨 Design Philosophy

- **Midnight teal dark theme** — calming, clinical-feeling, trustworthy
- **Playfair Display + DM Sans** — editorial warmth meets modern clarity
- **Glass morphism cards** — depth without visual heaviness
- **Animated breathing circle** — CSS-only, zero JS overhead
- **Real-time breathing timer** — live countdown via Streamlit

---

## 🏥 Safety & Ethics

- 🚨 Crisis keyword detection with immediate helpline display
- 📣 Clear disclaimer that MindFlow is not a substitute for professional care
- 🔒 No data stored server-side — all state is session-only (in-memory)
- 🇮🇳 India-specific helplines — iCall (9152987821), Vandrevala (1860-2662-345), NIMHANS

---

## 🛠️ Tech Stack

```
Python 3.10+
Streamlit 1.32+        — UI framework
Anthropic SDK 0.25+    — Backend AI (Claude claude-sonnet-4-5)
Plotly 5.20+           — Interactive mood charts
Pandas 2.2+            — Mood data processing
python-dotenv 1.0+     — Environment variable management
```

---

## 👤 Personalization

This app is personalized for **Bharathi** — the name is hardcoded in session state and displayed across the sidebar greeting, dashboard welcome, and AI chat opening message.

---

## 🎯 GDG Demo Flow (5 minutes)

```
1. Sidebar  → Log mood 4, 7, 9
2. Dashboard → Generate Affirmation
3. Chat      → "I've been feeling anxious about my presentation"
4. Journal   → Free Write → Analyze with Gemini
5. Breathing → Box Breathing → 3 rounds → Start
6. Insights  → Show mood timeline + gauge
7. Plan      → Select 2 concerns → Generate 7-day plan
```

---

*🌊 MindFlow · Powered by Gemini · Built with Python & Streamlit · Google Developer Groups 2025*