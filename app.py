import streamlit as st
from transformers import pipeline

st.set_page_config(page_title="AI Horror Story Generator", page_icon="👁️", layout="wide")

# Horror UI styling
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Creepster&family=Inter:wght@400;600;800&display=swap');

    .stApp {
        background:
            radial-gradient(circle at top, rgba(120,0,0,0.35), transparent 28%),
            radial-gradient(circle at bottom, rgba(0,0,0,0.95), rgba(0,0,0,1) 70%);
        color: #f4d6d6;
        font-family: 'Inter', sans-serif;
    }

    .horror-hero {
        border: 1px solid rgba(255, 70, 70, 0.35);
        background: linear-gradient(180deg, rgba(20,0,0,0.9), rgba(0,0,0,0.95));
        border-radius: 24px;
        padding: 28px;
        box-shadow: 0 0 40px rgba(255, 0, 0, 0.12), inset 0 0 35px rgba(255, 0, 0, 0.06);
        position: relative;
        overflow: hidden;
    }

    .horror-hero::before {
        content: "";
        position: absolute;
        inset: 0;
        background: linear-gradient(115deg, transparent 0%, rgba(255,255,255,0.03) 45%, transparent 50%);
        animation: flicker 5s infinite;
        pointer-events: none;
    }

    @keyframes flicker {
        0%, 100% { opacity: 0.15; }
        15% { opacity: 0.4; }
        18% { opacity: 0.05; }
        35% { opacity: 0.28; }
        60% { opacity: 0.12; }
        75% { opacity: 0.35; }
    }

    .title {
        font-family: 'Creepster', cursive;
        font-size: 68px;
        letter-spacing: 2px;
        color: #ff4d4d;
        text-shadow: 0 0 8px rgba(255,0,0,0.55), 0 0 22px rgba(255,0,0,0.25);
        margin-bottom: 6px;
    }

    .subtitle {
        font-size: 17px;
        color: #c9a7a7;
        max-width: 850px;
        line-height: 1.6;
    }

    .blood-card {
        background: rgba(18, 0, 0, 0.9);
        border: 1px solid rgba(255, 60, 60, 0.18);
        border-radius: 22px;
        padding: 22px;
        box-shadow: 0 0 30px rgba(255, 0, 0, 0.08);
    }

    .section-label {
        text-transform: uppercase;
        letter-spacing: 3px;
        font-size: 12px;
        color: #ff6b6b;
        margin-bottom: 12px;
    }

    .story-box {
        background: rgba(5, 5, 5, 0.95);
        border-left: 4px solid #8b0000;
        padding: 18px;
        border-radius: 16px;
        min-height: 200px;
        white-space: pre-wrap;
        color: #f7dada;
        box-shadow: inset 0 0 18px rgba(255, 0, 0, 0.05);
    }

    .stTextInput input, .stTextArea textarea {
        background: #0b0b0b !important;
        color: #ffecec !important;
        border: 1px solid rgba(255, 70, 70, 0.25) !important;
        border-radius: 14px !important;
    }

    div[data-baseweb="select"] > div {
        background-color: #0b0b0b !important;
        border: 1px solid rgba(255, 70, 70, 0.25) !important;
        border-radius: 14px !important;
    }

    .stButton button {
        background: linear-gradient(135deg, #4d0000, #b30000);
        color: white;
        border: none;
        border-radius: 14px;
        padding: 0.75rem 1.2rem;
        font-weight: 800;
        box-shadow: 0 0 18px rgba(255, 0, 0, 0.25);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .stButton button:hover {
        transform: translateY(-1px) scale(1.01);
        box-shadow: 0 0 26px rgba(255, 0, 0, 0.4);
    }

    .small-note {
        color: #aa8b8b;
        font-size: 13px;
        margin-top: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

@st.cache_resource
def load_generator():
    return pipeline("text-generation", model="gpt2")

with st.spinner("Waking the generator..."):
    generator = load_generator()

st.markdown(
    """
    <div class="horror-hero">
        <div class="title">AI HORROR STORY GENERATOR</div>
        <div class="subtitle">
            Type a beginning, choose a nightmare tone, and let GPT-2 crawl into the dark corners of your imagination.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")

left, right = st.columns([1, 1.2], gap="large")

with left:
    st.markdown('<div class="blood-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">Story Controls</div>', unsafe_allow_html=True)

    prompt = st.text_area(
        "Enter your nightmare prompt",
        value="The old mansion was silent until midnight when",
        height=140,
        placeholder="Write the beginning of a scary story...",
    )

    story_type = st.selectbox(
        "Choose a nightmare",
        ["Horror Story", "Space Horror", "Motivational (dark tone)"],
        index=0,
    )

    max_length = st.slider("Length", 50, 250, 120, 10)
    temperature = st.slider("Creativity", 0.1, 1.5, 0.9, 0.1)
    num_return_sequences = st.slider("Variations", 1, 3, 1, 1)

    generate = st.button("Summon the Story")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="small-note">Tip: Higher creativity makes the story stranger and more unpredictable.</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="blood-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">Generated Nightmare</div>', unsafe_allow_html=True)

    if generate:
        final_prompt = prompt.strip()
        if story_type == "Space Horror":
            final_prompt = final_prompt or "In the year 2050, the astronauts heard knocking from the other side of the airlock"
        elif story_type == "Motivational (dark tone)":
            final_prompt = final_prompt or "When fear tried to win, the boy took one step forward and said"
        else:
            final_prompt = final_prompt or "The old mansion was silent until midnight when"

        with st.spinner("Something is moving inside the code..."):
            result = generator(
                final_prompt,
                max_length=max_length,
                num_return_sequences=num_return_sequences,
                temperature=temperature,
                do_sample=True,
                top_k=50,
                top_p=0.95,
                pad_token_id=generator.tokenizer.eos_token_id,
            )

        for i, item in enumerate(result, start=1):
            st.markdown(f"**Version {i}**")
            st.markdown(f'<div class="story-box">{item["generated_text"]}</div>', unsafe_allow_html=True)
            st.write("")
    else:
        st.markdown(
            '<div class="story-box">The screen waits in the dark. Press <b>Summon the Story</b> and let the shadows speak.</div>',
            unsafe_allow_html=True,
        )

    st.markdown('</div>', unsafe_allow_html=True)
