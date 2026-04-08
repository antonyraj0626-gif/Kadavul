import streamlit as st
import google.generativeai as genai

# -----------------------------
# CONFIG
# -----------------------------
genai.configure(api_key="AIzaSyCreGZMJzsBfk92HoTe99weGFWuPCczd4g")  # 🔑 replace with your key

model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(page_title="AI Mock Interviewer", layout="centered")

st.title("🤖 AI Mock Interviewer (Gemini - Data Scientist)")

# -----------------------------
# QUESTION GENERATION
# -----------------------------
def get_questions():
    prompt = """
You are a technical interviewer.

Generate exactly 5 interview questions for a Data Scientist role.

Rules:
- Only questions
- No explanation
- No numbering
- One question per line
"""

    response = model.generate_content(prompt)
    questions = response.text.strip().split("\n")
    questions = [q.strip() for q in questions if q.strip()]
    return questions[:5]


# -----------------------------
# FEEDBACK SYSTEM
# -----------------------------
def get_feedback(answer):
    if len(answer.strip()) < 5:
        return "❌ Try to explain more clearly."
    elif "example" not in answer.lower():
        return "⚠️ Good attempt, try adding an example."
    else:
        return "✅ Excellent answer!"


# -----------------------------
# SESSION STATE INIT
# -----------------------------
if "questions" not in st.session_state:
    st.session_state.questions = get_questions()
    st.session_state.q_index = 0
    st.session_state.answers = []
    st.session_state.score = 0


# -----------------------------
# MAIN INTERVIEW FLOW
# -----------------------------
if st.session_state.q_index < len(st.session_state.questions):

    q = st.session_state.questions[st.session_state.q_index]

    st.subheader(f"Question {st.session_state.q_index + 1}")
    st.write(q)

    user_answer = st.text_area("Your Answer:", key=st.session_state.q_index)

    if st.button("Submit Answer"):

        feedback = get_feedback(user_answer)

        st.write("### 💬 Feedback")
        st.write(feedback)

        # Save answer
        st.session_state.answers.append(user_answer)

        # Score update
        if "Excellent" in feedback:
            st.session_state.score += 2
        elif "Good" in feedback:
            st.session_state.score += 1

        st.session_state.q_index += 1
        st.rerun()


# -----------------------------
# FINAL RESULT
# -----------------------------
else:
    st.success("🎉 Interview Completed!")

    st.subheader("📊 Your Performance Summary")

    total_score = 0

    for i, ans in enumerate(st.session_state.answers):

        feedback = get_feedback(ans)

        st.write(f"**Q{i+1}:** {ans}")
        st.write(f"➡️ Feedback: {feedback}")

        # scoring
        if "Excellent" in feedback:
            total_score += 2
        elif "Good" in feedback:
            total_score += 1

        st.write("")

    # FINAL SCORE
    st.subheader(f"⭐ Final Score: {total_score}/10")

    # FINAL EVALUATION
    if total_score >= 8:
        st.success("Excellent performance! You're interview ready 🚀")
    elif total_score >= 5:
        st.warning("Good attempt! Improve a few areas 👍")
    else:
        st.error("Needs improvement. Practice more 💡")