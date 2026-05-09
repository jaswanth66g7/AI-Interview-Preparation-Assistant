import streamlit as st
from questions import questions
from analyzer import analyze_answer
from feedback import generate_feedback

# Page Config
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🤖",
    layout="centered"
)

# Title
st.title("🤖 AI Interview Preparation Assistant")

st.markdown("---")

# Category Selection
category = st.selectbox(
    "Select Interview Category",
    list(questions.keys())
)

# Question Selection
selected_question = st.selectbox(
    "Choose a Question",
    questions[category]
)

# User Input
user_answer = st.text_area(
    "Type Your Answer Here",
    height=200
)

# Analyze Button
if st.button("Analyze My Answer"):

    if user_answer.strip() == "":
        st.warning("Please enter your answer.")

    else:

        result = analyze_answer(user_answer)

        feedback = generate_feedback(result["total_score"])

        st.markdown("---")

        st.subheader("📊 Performance Analysis")

        st.write("Confidence Score")
        st.progress(result["confidence_score"])

        st.write("Keyword Score")
        st.progress(result["keyword_score"])

        st.write("Answer Length Score")
        st.progress(result["length_score"])

        st.subheader("🏆 Overall Score")

        st.success(f"{result['total_score']} / 100")

        st.subheader("💡 AI Feedback")

        st.info(feedback)