import streamlit as st

st.set_page_config(
    page_title="Stell AI",
    page_icon="🎓",
    layout="wide"
)

# =====================================
# Header
# =====================================

st.title("🎓 Stell AI")

st.subheader("Your Personalized AI Learning Companion")

st.write(
    """
    Welcome to **Stell AI**.

    Stell AI is designed to understand **how you learn**,
    personalize your learning experience,
    and help you achieve academic success.
    """
)

st.divider()

# =====================================
# Academic Performance
# =====================================

st.header("📊 Academic Performance")

st.write(
    "Predict your academic performance using our machine learning model."
)

if st.button("Open Prediction Module"):

    st.success(
        "Prediction module coming in the next step!"
    )

st.divider()

# =====================================
# Upload Notes
# =====================================

st.header("📄 Upload Notes")

st.info("🚧 Coming Soon")

st.write(
    """
    Upload lecture notes, PDFs,
    PowerPoint slides and images.

    Stell AI will understand the material
    and explain difficult concepts.
    """
)

st.divider()

# =====================================
# AI Tutor
# =====================================

st.header("🧠 Learn with AI")

st.info("🚧 Coming Soon")

st.write(
    """
    Chat with your personal AI tutor.

    Stell AI adapts explanations
    based on how YOU learn.
    """
)

st.divider()

# =====================================
# Quiz
# =====================================

st.header("❓ Quiz Generator")

st.info("🚧 Coming Soon")

st.write(
    """
    Generate quizzes,
    assignments and practice exams
    from your uploaded materials.
    """
)

st.divider()

# =====================================
# Progress
# =====================================

st.header("📈 Learning Progress")

st.info("🚧 Coming Soon")

st.write(
    """
    Track strengths,
    weaknesses and overall improvement.
    """
)

st.divider()

# =====================================
# Planner
# =====================================

st.header("📅 Study Planner")

st.info("🚧 Coming Soon")

st.write(
    """
    Upload your academic calendar.

    Stell AI will generate
    personalized study schedules
    and revision plans.
    """
)