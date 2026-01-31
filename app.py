import streamlit as st
from logic import SkincareRecommender

st.set_page_config(
    page_title="AI Skincare Advisor",
    page_icon="🧴",
    layout="centered"
)

st.title("🧴 AI-Assisted Skincare Advisor")
st.write("Personalized skincare recommendations based on skin type and concerns.")

# ---- User Inputs ----
name = st.text_input("Your Name")
skin_type = st.selectbox(
    "Select your skin type",
    ["Oily", "Dry", "Combination", "Sensitive", "Normal"]
)

concerns = st.multiselect(
    "Select your skin concerns",
    ["Acne", "Dark Spots", "Dryness", "Aging", "Sensitivity"]
)

frequency = st.selectbox(
    "How often do you want to follow the routine?",
    ["Once a day", "Twice a day"]
)

# ---- Generate Recommendation ----
if st.button("Get My Skincare Routine"):
    if not name or not concerns:
        st.warning("Please fill in all fields.")
    else:
        recommender = SkincareRecommender()

        # Properly filling the dictionary that logic.py expects
        recommender.user_profile['skin_type'] = skin_type.lower()
        recommender.user_profile['concerns'] = [c.lower().replace(" ", "_") for c in concerns]
        recommender.user_profile['frequency'] = 2 if frequency == "Twice a day" else 1

        # Run the logic
        recommender.generate_recommendations()

        # Display the result in Streamlit
        st.success(f"Hello {name}! Here is your personalized routine:")
        st.markdown(recommender.recommendation_text)
        