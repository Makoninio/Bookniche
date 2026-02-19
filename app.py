# Install: pip install streamlit

import random
import streamlit as st

FANTASY_TROPES = [
    "Chosen one",
    "Found family",
    "Magic school",
    "Quest",
    "Dragons",
    "Cursed object",
    "Ancient prophecy",
    "Hidden royalty",
    "Portal fantasy",
    "Rival kingdoms",
    "Mythic creatures",
    "Mysterious villain",
    "Sword and sorcery",
    "Urban fantasy",
    "Witch coven",
    "Talking animals",
    "Enchanted forests",
    "Mythical quests",
]

ROMANCE_TROPES = [
    "Enemies to lovers",
    "Friends to lovers",
    "Fake dating",
    "Second chance",
    "Forbidden love",
    "Slow burn",
    "Grumpy/sunshine",
    "Only one bed",
    "Marriage of convenience",
    "Secret identity",
    "Workplace romance",
    "Opposites attract",
    "Best friends",
    "Secret admirer",
    "Kind gestures",
    "Sweet first date",
    "Supportive partner",
    "Heartfelt letters",
]

SAFE_RECS = {
    "Fantasy": [
        {
            "title": "The Girl Who Drank the Moon",
            "author": "Kelly Barnhill",
            "why": "A magical adventure with found family, mythic creatures, and an ancient prophecy.",
        },
        {
            "title": "Howl's Moving Castle",
            "author": "Diana Wynne Jones",
            "why": "A charming tale featuring a cursed object, a mysterious wizard, and a whimsical quest.",
        },
        {
            "title": "The Lion, the Witch and the Wardrobe",
            "author": "C. S. Lewis",
            "why": "A classic portal fantasy with rival kingdoms, a hidden prophecy, and brave young heroes.",
        },
        {
            "title": "Percy Jackson & the Olympians: The Lightning Thief",
            "author": "Rick Riordan",
            "why": "A modern quest filled with mythic creatures, hidden heritage, and an ancient prophecy.",
        },
        {
            "title": "The Hobbit",
            "author": "J. R. R. Tolkien",
            "why": "A cozy adventure with a grand quest, dragons, and a courageous unlikely hero.",
        },
    ],
    "Romance": [
        {
            "title": "To All the Boys I've Loved Before",
            "author": "Jenny Han",
            "why": "A sweet story with fake dating, heartfelt letters, and gentle, supportive romance.",
        },
        {
            "title": "Anna and the French Kiss",
            "author": "Stephanie Perkins",
            "why": "A warm slow-burn romance with best friends, kind gestures, and heartfelt moments.",
        },
        {
            "title": "Love & Gelato",
            "author": "Jenna Evans Welch",
            "why": "A sunny, heartfelt romance with a sweet first date vibe and gentle feelings.",
        },
        {
            "title": "Because You'll Never Meet Me",
            "author": "Leah Thomas",
            "why": "A tender, friendship-forward story with heartfelt letters and supportive connections.",
        },
        {
            "title": "Tweet Cute",
            "author": "Emma Lord",
            "why": "A fun, feel-good romance with opposites attract, kind gestures, and a slow burn.",
        },
    ],
    "Both": [
        {
            "title": "Ella Enchanted",
            "author": "Gail Carson Levine",
            "why": "A fairy-tale adventure with a cursed object, kind-hearted characters, and a sweet romance.",
        },
        {
            "title": "Stardust",
            "author": "Neil Gaiman",
            "why": "A magical quest featuring enchanted forests, a mysterious villain, and a tender love story.",
        },
        {
            "title": "The Princess Bride",
            "author": "William Goldman",
            "why": "A playful mix of adventure and romance with sword-and-sorcery and true love.",
        },
        {
            "title": "The School for Good and Evil",
            "author": "Soman Chainani",
            "why": "A magic school tale with friendship, rivalry, and a touch of sweet romance.",
        },
        {
            "title": "The River Has Teeth",
            "author": "Erica Waters",
            "why": "A spooky, magical story with witches, found family, and a gentle romance thread.",
        },
    ],
}

st.set_page_config(page_title="BookNiche", page_icon="📚", layout="wide")

st.title("BookNiche")
st.caption("Select tropes and get tailored Fantasy/Romance recommendations.")

st.markdown(
    """
    <style>
    :root {
        --ink: #3b4a6b;
        --sun: #fff3c4;
        --sky: #e2f5ff;
        --mint: #e1fae1;
        --rose: #ffe3ec;
        --cloud: #ffffff;
    }
    .app-hero {
        background:
            radial-gradient(circle at 15% 20%, var(--mint) 0%, transparent 45%),
            radial-gradient(circle at 80% 0%, var(--rose) 0%, transparent 45%),
            linear-gradient(135deg, var(--sun) 0%, var(--sky) 100%);
        border: 2px solid var(--ink);
        padding: 20px 24px;
        border-radius: 18px;
        box-shadow: 4px 4px 0 var(--ink);
        margin-bottom: 18px;
        font-family: 'Trebuchet MS', 'Comic Sans MS', sans-serif;
    }
    .pill {
        display: inline-block;
        background: #5c6f91;
        color: #ffffff;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 12px;
        margin-right: 6px;
        margin-bottom: 6px;
        letter-spacing: 0.2px;
    }
    .section-card {
        border: 1px solid #d7e1f2;
        border-radius: 16px;
        padding: 14px 16px 6px 16px;
        background: var(--cloud);
        box-shadow: 0 6px 18px rgba(59, 74, 107, 0.08);
        margin-bottom: 18px;
    }
    .rec-card {
        border: 1px solid #d7e1f2;
        border-radius: 16px;
        padding: 16px 18px;
        background: var(--cloud);
        box-shadow: 0 8px 20px rgba(59, 74, 107, 0.12);
        margin-bottom: 16px;
    }
    .rec-title {
        font-size: 20px;
        font-weight: 700;
    }
    .rec-author {
        font-size: 14px;
        color: #2c3e50;
        margin-top: -2px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Session state defaults
if "results" not in st.session_state:
    st.session_state.results = None
if "last_error" not in st.session_state:
    st.session_state.last_error = None

st.markdown(
    """
    <div class="app-hero">
        <div style="font-size: 20px; font-weight: 700;">Welcome to BookNiche!</div>
        <div style="margin-top: 6px;">
            Pick the story ingredients you love, and we’ll suggest books to match.
        </div>
        <div style="margin-top: 10px;">
            <span class="pill">Kid-friendly</span>
            <span class="pill">Fantasy &amp; Romance</span>
            <span class="pill">Quick picks</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader("Choose Your Adventure")

genre_focus = st.selectbox(
    "Genre focus",
    [
        "Fantasy",
        "Romance",
        "Both",
        "Mystery",
        "Science Fiction",
        "Historical",
        "Contemporary",
        "Adventure",
        "Humor",
    ],
    index=2,
    key="genre_focus",
)

st.markdown('<div class="section-card">', unsafe_allow_html=True)
cols = st.columns(2, gap="large")
with cols[0]:
    fantasy_selection = st.multiselect(
        "Fantasy tropes",
        FANTASY_TROPES,
        key="fantasy_selection",
    )

with cols[1]:
    romance_selection = st.multiselect(
        "Romance tropes",
        ROMANCE_TROPES,
        key="romance_selection",
    )
st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="section-card">', unsafe_allow_html=True)
cols = st.columns(2, gap="large")
with cols[0]:
    reading_vibe = st.radio(
        "Reading vibe",
        ["Cozy and gentle", "Adventurous", "Epic and daring"],
        horizontal=True,
        key="reading_vibe",
    )
    pacing = st.select_slider(
        "Pacing",
        options=["Slow and cozy", "Balanced", "Fast-paced"],
        value="Balanced",
        key="pacing",
    )
    book_length = st.select_slider(
        "Book length",
        options=["Short", "Medium", "Long"],
        value="Medium",
        key="book_length",
    )

with cols[1]:
    age_group = st.radio(
        "Age group",
        ["Middle Grade", "Young Adult", "Adult"],
        horizontal=True,
        key="age_group",
    )
    series_pref = st.radio(
        "Series preference",
        ["Standalone", "Series", "Either"],
        horizontal=True,
        key="series_pref",
    )
    pov = st.selectbox(
        "Point of view",
        ["First person", "Third person", "Either"],
        index=2,
        key="pov",
    )
st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="section-card">', unsafe_allow_html=True)
cols = st.columns(2, gap="large")
with cols[0]:
    tone = st.multiselect(
        "Tone",
        ["Heartwarming", "Hopeful", "Funny", "Mysterious", "Wholesome", "Emotional"],
        key="tone",
    )
with cols[1]:
    themes = st.multiselect(
        "Themes",
        ["Friendship", "Courage", "Family", "Self-discovery", "Teamwork", "Kindness"],
        key="themes",
    )
st.markdown("</div>", unsafe_allow_html=True)

submit = st.button("Find My Next Read", type="primary")


def build_recommendations():
    chosen_tropes = fantasy_selection + romance_selection
    few_tropes = len(chosen_tropes) < 2
    base_pool = SAFE_RECS.get(genre_focus, SAFE_RECS["Both"])
    pool = base_pool.copy()
    random.shuffle(pool)
    recs = pool[:4]

    for rec in recs:
        trope_hint = ", ".join(chosen_tropes[:2]) if chosen_tropes else "your favorite tropes"
        broad_note = " Results are a bit broader since only a few tropes were picked." if few_tropes else ""
        extra = []
        if tone:
            extra.append("tone: " + ", ".join(tone[:2]))
        if themes:
            extra.append("themes: " + ", ".join(themes[:2]))
        if extra:
            extra_note = " Extra preferences: " + "; ".join(extra) + "."
        else:
            extra_note = ""
        rec["why"] = f"{rec['why']} This matches {trope_hint}.{broad_note}{extra_note}"

    return {"recommendations": recs}


if submit:
    st.session_state.last_error = None

    if (len(fantasy_selection) + len(romance_selection)) < 1:
        st.session_state.last_error = "Please select at least one trope."
    else:
        with st.spinner("Finding your next read..."):
            st.session_state.results = build_recommendations()

if st.session_state.last_error:
    st.error(st.session_state.last_error)

results = st.session_state.results
if results and isinstance(results, dict):
    recs = results.get("recommendations", [])

    if recs:
        st.subheader("Your Book Picks")
        for rec in recs:
            title = (rec.get("title") or "").strip()
            author = (rec.get("author") or "").strip()
            why = (rec.get("why") or "").strip()

            display_title = title if title else "Untitled"
            display_author = author if author else ""
            st.markdown(
                f"""
                <div class="rec-card">
                    <div class="rec-title">{display_title}</div>
                    <div class="rec-author">{display_author}</div>
                    <div style="margin-top: 8px;"><strong>Why it matches:</strong> {why}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
