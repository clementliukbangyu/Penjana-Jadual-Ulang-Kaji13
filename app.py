import streamlit as st
from schedule_generator import generate_weekly_schedule

# ========================
# SUBJECT LIST (16 only)
# ========================
SUBJECTS = [
    "Bahasa Melayu",
    "English",
    "Chinese",
    "Science",
    "Mathematics",
    "Sejarah",
    "Geografi",
    "Account",
    "Pendidikan Seni Visual",
    "Sains Komputer",
    "Pendidikan Moral",
    "Pendidikan Islam",
    "Additional Mathematics",
    "Physics",
    "Biologi",
    "Chemistry"
]

# ========================
# PAGE CONFIG & STYLES
# ========================
st.set_page_config(page_title="Penjana Jadual Ulang Kaji", layout="wide")

st.markdown("""
    <style>
    /* Background animation */
    body {
        background: linear-gradient(-45deg, #1a1a1a, #2c2c2c, #111, #000);
        background-size: 400% 400%;
        animation: gradientBG 12s ease infinite;
        color: white !important;
    }
    @keyframes gradientBG {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    /* Buttons styling */
    div.stButton > button {
        background: #3b82f6;
        color: white;
        border-radius: 10px;
        padding: 0.6em 1.2em;
        font-weight: 600;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background: #2563eb;
        transform: scale(1.05);
    }
    </style>
""", unsafe_allow_html=True)

st.title("📚 Penjana Jadual Ulang Kaji")

# ========================
# STEP 1: CATEGORY
# ========================
kategori = st.radio("Pilih Kategori:", ["Tingkatan 1-3", "Sastera", "Sains"])

# ========================
# STEP 2: SUBJECTS
# ========================
st.subheader("Pilih Subjek")

# Session state to handle select all / clear all
if "selected_subjects" not in st.session_state:
    st.session_state.selected_subjects = []

col1, col2 = st.columns([1,1])

with col1:
    if st.button("✅ Pilih Semua"):
        st.session_state.selected_subjects = SUBJECTS.copy()
with col2:
    if st.button("❌ Kosongkan Semua"):
        st.session_state.selected_subjects = []

selected_subjects = st.multiselect(
    "Subjek",
    SUBJECTS,
    default=st.session_state.selected_subjects
)
st.session_state.selected_subjects = selected_subjects

# ========================
# STEP 3: DIFFICULTY
# ========================
difficulties = {}
if selected_subjects:
    st.subheader("Pilih Tahap Kesukaran")
    for subj in selected_subjects:
        difficulties[subj] = st.selectbox(
            f"{subj} - Tahap",
            ["Mudah", "Sederhana", "Sukar"],
            key=f"diff_{subj}"
        )

# ========================
# STEP 4: STUDY SETTINGS
# ========================
st.subheader("Tetapan Masa Belajar")
study_hours = st.number_input("Jumlah Jam Belajar Seminggu", 1, 100, 20)
daily_hours = st.number_input("Jam Belajar Sehari", 1, 12, 4)
subjects_per_day = st.number_input("Bilangan Subjek Sehari", 1, 10, 3)

# ========================
# STEP 5: GENERATE SCHEDULE
# ========================
if st.button("📅 Jana Jadual"):
    if not selected_subjects:
        st.error("Sila pilih sekurang-kurangnya satu subjek!")
    else:
        schedule = generate_weekly_schedule(
            selected_subjects,
            study_hours,
            daily_hours,
            subjects_per_day
        )
        st.success("✅ Jadual berjaya dijana!")
        st.write(schedule)
