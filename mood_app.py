import streamlit as st

# ---------------- BASIC PAGE CONFIG ----------------
st.set_page_config(page_title="Mood Guide", page_icon="🧭", layout="wide")

# ---------------- LANGUAGE SWITCH ----------------
st.sidebar.title("Language / اللغة")
lang = st.sidebar.radio("", ["English", "العربية"])

# ---------------- SIMPLE AI REPLY FUNCTION ----------------
def ai_reply(mood_label, mood_data, user_text, lang_code):
    if lang_code == "English":
        text = f"""
Your current mood: {mood_label}

Recommended actions:
- DO: {", ".join(mood_data["do"][:2])}
- AVOID: {", ".join(mood_data["dont"][:2])}

You said: "{user_text}"

Advice:
Pick ONE small action from your DO list and apply it in the next 30 
minutes.
"""
        return text
    else:
        text = f"""
حالتك الحالية: {mood_label}

أنصحك الآن بـ:
✔ افعل: {", ".join(mood_data["do"][:2])}
✘ تجنب: {", ".join(mood_data["dont"][:2])}

كتبت: "{user_text}"

نصيحة:
اختر خطوة صغيرة من قائمة (افعل) ونفّذها خلال ٣٠ دقيقة.
"""
        return text

# ---------------- ENGLISH MOODS ----------------
EN = {
    "Calm 🙂": {
        "description": """You feel calm and stable today.""",
        "do": [
            """Work steadily.""",
            """Take one small step.""",
            """Organize something small."""
        ],
        "dont": [
            """Avoid stress.""",
            """Avoid overloading tasks."""
        ],
        "ritual": """Write a short plan for today.""",
        "rule": """Consistency beats intensity.""",
        "prediction": """Your stability will likely continue."""
    },
    "Happy 😃": {
        "description": """You have high positive energy today.""",
        "do": [
            """Start something important.""",
            """Do one deep-focus session.""",
            """Move your body a little."""
        ],
        "dont": [
            """Avoid starting too many new tasks.""",
            """Avoid impulsive decisions."""
        ],
        "ritual": """Do one 30–45 minute focus block.""",
        "rule": """Use your energy wisely.""",
        "prediction": """Your energy may drop later, plan some rest."""
    },
    "Stressed 😰": {
        "description": """Your mind feels overloaded today.""",
        "do": [
            """Focus on one task only.""",
            """Break tasks into tiny steps.""",
            """Take slow breathing breaks."""
        ],
        "dont": [
            """Avoid multitasking.""",
            """Avoid big decisions."""
        ],
        "ritual": """Try one minute of slow breathing.""",
        "rule": """Slow is smooth, smooth is fast.""",
        "prediction": """Stress may rise at night if you overload 
yourself."""
    },
    "Sad 😔": {
        "description": """Your energy is low today.""",
        "do": [
            """Do the easiest version of your tasks.""",
            """Organize a very small space.""",
            """Get some natural light."""
        ],
        "dont": [
            """Avoid harsh self-judgment.""",
            """Avoid major life decisions."""
        ],
        "ritual": """Write one tiny goal for today.""",
        "rule": """Small steps still count as progress.""",
        "prediction": """Your mood may slightly improve after a small 
win."""
    },
    "Angry 😡": {
        "description": """You are emotionally charged today.""",
        "do": [
            """Walk or stretch to release tension.""",
            """Delay emotional replies.""",
            """Do simple, low-stakes tasks."""
        ],
        "dont": [
            """Avoid arguments.""",
            """Avoid financial or life decisions.""",
            """Avoid instant reactions."""
        ],
        "ritual": """Take a 10-minute break away from screens.""",
        "rule": """No big decisions when you are angry.""",
        "prediction": """You will see things more clearly tomorrow."""
    },
    "Confused 🤯": {
        "description": """Your mind feels scattered or unfocused 
today.""",
        "do": [
            """Do a short brain dump on paper.""",
            """Choose one clear priority.""",
            """Take one tiny next step."""
        ],
        "dont": [
            """Avoid trying to fix everything in one day.""",
            """Avoid keeping thoughts only in your head."""
        ],
        "ritual": """Write non-stop for 3 minutes to clear your mind.""",
        "rule": """Clarity comes before action.""",
        "prediction": """Once you pick a direction, your mind will calm 
down."""
    }
}

# ---------------- ARABIC MOODS ----------------
AR = {
    "هادئ 🙂": {
        "description": """أنت مستقر اليوم.""",
        "do": [
            """اعمل بهدوء.""",
            """خذ خطوة صغيرة نحو هدفك.""",
            """رتّب مساحة بسيطة حولك."""
        ],
        "dont": [
            """تجنب التوتر الزائد.""",
            """تجنب تحميل نفسك مهام كثيرة."""
        ],
        "ritual": """اكتب خطة بسيطة لليوم.""",
        "rule": """الاستمرار أهم من السرعة.""",
        "prediction": """ستبقى حالتك مستقرة بإذن الله."""
    },
    "سعيد 😃": {
        "description": """طاقتك عالية اليوم.""",
        "do": [
            """ابدأ مهمة مهمة كنت تؤجلها.""",
            """قم بجلسة تركيز عميق واحدة.""",
            """تحرك قليلاً بالمشي أو الإطالة."""
        ],
        "dont": [
            """تجنب بدء مشاريع كثيرة في نفس اليوم.""",
            """تجنب القرارات السريعة بدون تفكير."""
        ],
        "ritual": """كافئ نفسك بعد إنجاز بسيط.""",
        "rule": """استغل طاقتك بذكاء وليس بعشوائية.""",
        "prediction": """قد تنخفض طاقتك مساءً، فخطط لوقت راحة."""
    },
    "متوتر 😰": {
        "description": """عقلك مشغول اليوم.""",
        "do": [
            """ركز على مهمة واحدة فقط.""",
            """قسّم المهمة إلى خطوات صغيرة.""",
            """خذ فترات راحة قصيرة للتنفس."""
        ],
        "dont": [
            """تجنب تعدد المهام.""",
            """تجنب القرارات الكبيرة اليوم."""
        ],
        "ritual": """جرّب تنفس بطيء لمدة دقيقة.""",
        "rule": """الهدوء أول خطوة لاستعادة التحكم.""",
        "prediction": """قد يزيد التوتر في آخر اليوم إن لم تخفف الحمل."""
    },
    "حزين 😔": {
        "description": """طاقتك منخفضة اليوم.""",
        "do": [
            """اختر أسهل مهمة ممكنة.""",
            """رتب مساحة صغيرة جداً.""",
            """تعرض للضوء الطبيعي قدر الإمكان."""
        ],
        "dont": [
            """تجنب جلد الذات.""",
            """تجنب اتخاذ قرارات مصيرية."""
        ],
        "ritual": """اكتب هدفًا صغيرًا واحدًا لهذا اليوم.""",
        "rule": """خطوة صغيرة أفضل من الوقوف مكانك.""",
        "prediction": """قد يتحسن شعورك بعد إنجاز بسيط."""
    },
    "غاضب 😡": {
        "description": """أنت مشحون عاطفيًا اليوم.""",
        "do": [
            """تحرك قليلًا بالمشي أو التمارين الخفيفة.""",
            """أجّل الردود والرسائل التي تثيرك.""",
            """قم بمهام بسيطة لا تحتاج تركيزًا كبيرًا."""
        ],
        "dont": [
            """تجنب النقاشات الحادة.""",
            """تجنب القرارات المهمة أو المالية.""",
            """تجنب الرد الفوري عند الغضب."""
        ],
        "ritual": """خذ استراحة 10 دقائق بعيدًا عن الشاشات.""",
        "rule": """أجّل القرارات حتى تهدأ مشاعرك.""",
        "prediction": """غدًا غالبًا سيكون أوضح وأسهل عليك."""
    },
    "مشوش 🤯": {
        "description": """تفكيرك مشتت اليوم.""",
        "do": [
            """اكتب كل ما في بالك على ورقة.""",
            """اختر أولوية واحدة فقط لليوم.""",
            """ابدأ بخطوة بسيطة جدًا في تلك الأولوية."""
        ],
        "dont": [
            """لا تحاول حل كل مشاكلك في يوم واحد.""",
            """لا تترك كل أفكارك داخل رأسك فقط."""
        ],
        "ritual": """اكتب لمدة 3 دقائق بدون توقف لتفريغ ذهنك.""",
        "rule": """الوضوح قبل الفعل دائمًا.""",
        "prediction": """سترتاح أكثر بعد تحديد اتجاه واضح."""
    }
}

# ---------------- PICK DATA BY LANGUAGE ----------------
if lang == "English":
    DATA = EN
    main_title = "🧭 Mood-Based Daily Guide"
    select_label = "How do you feel right now?"
    do_title = "✅ What to DO"
    avoid_title = "❌ What to AVOID"
    ai_title = "🤖 AI Mood Coach"
    ai_placeholder = "Describe your situation or ask for advice..."
else:
    DATA = AR
    main_title = "🧭 دليل يومك حسب حالتك المزاجية"
    select_label = "كيف تشعر الآن؟"
    do_title = "✅ ماذا تفعل اليوم"
    avoid_title = "❌ ما الذي يجب تجنبه"
    ai_title = "🤖 مساعد المزاج الذكي"
    ai_placeholder = "صف حالتك أو اسأل عن نصيحة..."

# ---------------- PAGE TITLE ----------------
st.title(main_title)

# ---------------- MOOD SELECTION ----------------
mood = st.selectbox(select_label, list(DATA.keys()))
info = DATA[mood]

# ---------------- SIMPLE CSS CARD STYLE ----------------
st.markdown(
    """
    <style>
    .mood-card {
        background-color: #f9fafb;
        border-radius: 14px;
        padding: 14px 16px;
        margin-bottom: 10px;
        border: 1px solid #e5e7eb;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- LAYOUT: LEFT (GUIDE) / RIGHT (AI CHAT) ----------------
left_col, right_col = st.columns([2, 1])

with left_col:
    st.markdown(
        f"<div class='mood-card'><b>{info['description']}</b></div>",
        unsafe_allow_html=True,
    )

    st.subheader(do_title)
    for item in info["do"]:
        st.write("- " + item)

    st.subheader(avoid_title)
    for item in info["dont"]:
        st.write("- " + item)

with right_col:
    st.subheader(ai_title)

    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []

    for role, msg in st.session_state["chat_history"]:
        with st.chat_message(role):
            st.write(msg)

    user_msg = st.chat_input(ai_placeholder)

    if user_msg:
        st.session_state["chat_history"].append(("user", user_msg))
        reply = ai_reply(mood, info, user_msg, lang)
        st.session_state["chat_history"].append(("assistant", reply))
        with st.chat_message("assistant"):
            st.write(reply)

