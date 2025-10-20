import streamlit as st

st.set_page_config(page_title="Happy Birthday!", page_icon="🎂", layout="centered")

# --- Aesthetic CSS for pastel pink background and bigger font ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Pacifico&family=Caveat:wght@700&display=swap');
    html, body, .main {
        background: linear-gradient(135deg, #ffd6ec 0%, #ffe0f7 100%) !important;
    }
    .card {
        background: rgba(255,255,255,0.82);
        border-radius: 32px;
        box-shadow: 0 4px 32px rgba(242, 176, 255, 0.26);
        max-width: 520px;
        margin: 45px auto 10px auto;
        padding: 38px 28px 18px 28px;
    }
    .banner {
        font-family: 'Pacifico', cursive;
        color: #f15bb5;
        font-size: 2.7em;
        text-align: center;
        margin-bottom: 18px;
        margin-top: 4px;
        letter-spacing: 2px;
        text-shadow: 1px 2px 8px #fff1fc;
    }
    .quiz-q {
        font-family: 'Caveat', cursive;
        color: #9d4edd;
        font-size: 2.1em;
        margin-bottom: 18px;
        text-align: center;
    }
    .msg {
        font-family: 'Caveat', cursive;
        color: #661a4a;
        font-size: 1.6em;
        text-align: center;
        margin: 25px 0 15px 0;
    }
    .hearts {
        font-size: 2.7em;
        text-align: center;
        color: #f15bb5;
        font-family: 'Pacifico', cursive;
        margin-bottom: 1em;
        letter-spacing: 0.25em;
    }
    .footer {
        font-family: 'Pacifico', cursive;
        color: #f15bb5;
        text-align: center;
        font-size: 1.4em;
        margin-top: 32px;
        margin-bottom: 15px;
    }
    .stRadio > div, .stButton > button, .st-bb {
        font-size: 1.3em !important;
    }
    .st-bw {
        font-size: 1.2em !important;
    }
    </style>
""", unsafe_allow_html=True)

def draw_confetti():
    return '<div style="text-align:center;"><span style="font-size:2.7em;">✨🎊🎉✨</span></div>'

st.markdown(draw_confetti(), unsafe_allow_html=True)
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="banner">🎉🎈 HAPPY BIRTHDAY! 🎈🎉</div>', unsafe_allow_html=True)
st.markdown('<div class="hearts">💖 💜 💛 💚 💙</div>', unsafe_allow_html=True)

# --- Quiz Section ---
questions = [
    {
        "question": "How old are you turning today?",
        "options": [
            "Forever 20",
            "Too young to remember",
            "Old enough for cake!",
            "Just right 😉",
        ]
    },
    {
        "question": "What's the BEST way to celebrate your birthday?",
        "options": [
            "A romantic evening (with me)",
            "Playing VALO all day",
            "Getting a new gf (👀)",
            "Going to kake",
        ]
    },
    {
        "question": "Final one! Are you ready for your birthday wish?",
        "options": [
            "Heck yes!",
            "Always ready!",
            "Bring it on!",
            "Only if it’s from you ❤️",
        ]
    }
]

if "quiz_step" not in st.session_state:
    st.session_state.quiz_step = 0
    st.session_state.responses = []
    st.session_state.candles = True  # For the cake section after quiz

if st.session_state.quiz_step < len(questions):
    q = questions[st.session_state.quiz_step]
    st.markdown(f'<div class="quiz-q">{q["question"]}</div>', unsafe_allow_html=True)
    pick = st.radio("", q["options"], key=f"q{st.session_state.quiz_step}")
    if st.button("Next ➡️"):
        st.session_state.responses.append(pick)
        st.session_state.quiz_step += 1
        st.experimental_rerun()
else:
    st.balloons()
    st.markdown('<div class="quiz-q">Here comes your cake! 🎂</div>', unsafe_allow_html=True)

    # ---- Cake Drawing with Candles ----
    def cake_svg(candles_on=True):
        # SVG for cute 3-tier cake with (or without) flames
        flame = '<ellipse cx="40" cy="48" rx="6" ry="10" fill="#ffd700"/>' if candles_on else ''
        flame2 = '<ellipse cx="80" cy="48" rx="6" ry="10" fill="#ffd700"/>' if candles_on else ''
        flame3 = '<ellipse cx="120" cy="48" rx="6" ry="10" fill="#ffd700"/>' if candles_on else ''
        return f'''
        <svg width="270" height="300" viewBox="0 0 160 210" fill="none" xmlns="http://www.w3.org/2000/svg">
          <!-- Cake Plate -->
          <ellipse cx="80" cy="200" rx="70" ry="12" fill="#fbb1fd"/>
          <!-- Bottom Layer -->
          <rect x="20" y="130" width="120" height="55" rx="28" fill="#ffe1f2" stroke="#fbb1fd" stroke-width="3"/>
          <ellipse cx="80" cy="130" rx="60" ry="22" fill="#ffe1f2" stroke="#fbb1fd" stroke-width="3"/>
          <!-- Middle Layer -->
          <rect x="35" y="90" width="90" height="45" rx="22" fill="#fcd5ce" stroke="#fbb1fd" stroke-width="3"/>
          <ellipse cx="80" cy="90" rx="45" ry="17" fill="#fcd5ce" stroke="#fbb1fd" stroke-width="3"/>
          <!-- Top Layer -->
          <rect x="50" y="60" width="60" height="32" rx="15" fill="#a3c4f3" stroke="#fbb1fd" stroke-width="3"/>
          <ellipse cx="80" cy="60" rx="30" ry="12" fill="#a3c4f3" stroke="#fbb1fd" stroke-width="3"/>
          <!-- Decorations (dots) -->
          <circle cx="45" cy="145" r="7" fill="#fbb1fd"/>
          <circle cx="80" cy="150" r="7" fill="#fbb1fd"/>
          <circle cx="115" cy="145" r="7" fill="#fbb1fd"/>
          <circle cx="58" cy="115" r="6" fill="#fbb1fd"/>
          <circle cx="102" cy="115" r="6" fill="#fbb1fd"/>
          <circle cx="80" cy="75" r="5" fill="#fbb1fd"/>
          <!-- Candles -->
          <rect x="37" y="50" width="6" height="20" rx="3" fill="#fff" stroke="#aaa" stroke-width="1"/>
          <rect x="77" y="45" width="6" height="20" rx="3" fill="#fff" stroke="#aaa" stroke-width="1"/>
          <rect x="117" y="50" width="6" height="20" rx="3" fill="#fff" stroke="#aaa" stroke-width="1"/>
          <!-- Flames -->
          {flame}
          {flame2}
          {flame3}
        </svg>
        '''

    st.markdown('<div style="text-align:center;">', unsafe_allow_html=True)
    st.markdown(cake_svg(st.session_state.candles), unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state.candles:
        if st.button("Blow out the candles! 🕯️"):
            st.session_state.candles = False
            st.experimental_rerun()
    else:
        st.markdown('<div class="msg">Make a wish and smile! The candles are out 🕯️✨</div>', unsafe_allow_html=True)

    # --- Cute message ---
    st.markdown('<div class="msg">You make every day brighter and I am so grateful to have you as my boyfriend.<br>'
        'I hope your birthday is as amazing as you are.<br><br>'
        '<b>Love you loads! &lt;3</b></div>', unsafe_allow_html=True)
    st.markdown('<div class="msg">Now go blow out your candles and make a wish!<br>'
        '(P.S. I already wished for you to have the best girlfriend forever!<br>'
        '(jk, I wished for you to be happy always)) 🥰</div>', unsafe_allow_html=True)
    st.markdown('<div class="hearts">💖 💜 💛 💚 💙</div>', unsafe_allow_html=True)
    st.markdown('<div class="footer">With all my love, Tanvi 💖</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
st.markdown(draw_confetti(), unsafe_allow_html=True)