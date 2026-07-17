import streamlit as st
import pandas as pd

st.set_page_config(page_title="FutureMirror", page_icon="🚀", layout="wide")

# ---------- Header ----------
st.title("🚀 FutureMirror - AI Career & Life Simulator")
st.markdown("### Predict your best career path, salary range, and 90-day roadmap")
st.markdown("---")

# ---------- Inputs ----------
col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Your Name", "Deepika")
    skills = st.multiselect(
        "Select your skills",
        ["Python", "Java", "C", "HTML", "CSS", "JavaScript", "Communication", "Problem Solving"]
    )
    interest = st.selectbox("Your Interest", ["AI", "Web Development", "Cloud", "Cybersecurity", "Data Science"])

with col2:
    hours = st.slider("Study hours per day", 1, 10, 3)
    target_salary = st.selectbox("Target Salary", ["5 LPA", "8 LPA", "12 LPA", "20 LPA+"])
    experience = st.selectbox("Experience Level", ["Beginner", "Intermediate", "Advanced"])

st.markdown("---")

# ---------- AI Recommendation Logic ----------
career = ""
salary = ""
confidence = 0

if interest == "AI" and "Python" in skills:
    career = "AI Full Stack Developer"
    salary = "₹7-10 LPA"
    confidence = 92
elif interest == "Web Development" and ("HTML" in skills or "JavaScript" in skills):
    career = "Frontend / Full Stack Developer"
    salary = "₹6-9 LPA"
    confidence = 88
elif interest == "Cloud":
    career = "Cloud Engineer"
    salary = "₹8-12 LPA"
    confidence = 85
elif interest == "Cybersecurity":
    career = "Security Analyst"
    salary = "₹7-11 LPA"
    confidence = 83
else:
    career = "Software Developer"
    salary = "₹5-8 LPA"
    confidence = 80

# ---------- Score Calculation ----------
score = 50
score += len(skills) * 5
score += hours * 2

if experience == "Intermediate":
    score += 10
elif experience == "Advanced":
    score += 20

score = min(score, 100)

# ---------- Results ----------
st.subheader("🔮 AI Prediction Results")

col3, col4, col5 = st.columns(3)

with col3:
    st.metric("Recommended Career", career)

with col4:
    st.metric("Predicted Salary", salary)

with col5:
    st.metric("Success Probability", f"{score}%")

st.progress(score / 100)

# ---------- Risk Level ----------
if score >= 85:
    st.success("🟢 Low Risk - Strong profile for your target career")
elif score >= 65:
    st.warning("🟡 Moderate Risk - Improve 1-2 key skills")
else:
    st.error("🔴 High Risk - Focus on core technical skills first")

# ---------- Skills Gap ----------
st.subheader("📚 Skills Gap Analysis")

required = {
    "AI": ["Python", "Problem Solving"],
    "Web Development": ["HTML", "CSS", "JavaScript"],
    "Cloud": ["Python", "Communication"],
    "Cybersecurity": ["Problem Solving", "Communication"],
    "Data Science": ["Python", "Problem Solving"]
}

missing = [s for s in required[interest] if s not in skills]

if missing:
    st.write("⚠️ Recommended skills to learn:")
    for m in missing:
        st.write(f"- {m}")
else:
    st.write("✅ You already have the core skills for this path.")

# ---------- 90-Day Roadmap ----------
st.subheader("🗓️ Your Personalized 90-Day Roadmap")

roadmap = pd.DataFrame({
    "Phase": ["Days 1-30", "Days 31-60", "Days 61-90"],
    "Focus": [
        "Learn fundamentals + GitHub",
        "Build projects",
        "Create portfolio & apply for internships"
    ],
    "Target": [
        "2 small programs daily",
        "1 mini project",
        "1 complete portfolio project"
    ]
})

st.table(roadmap)

# ---------- Future Simulation ----------
st.subheader("📈 Future Simulation")

future = pd.DataFrame({
    "Timeline": ["Today", "3 Months", "6 Months", "1 Year"],
    "Estimated Growth": [score, min(score + 10, 100), min(score + 20, 100), min(score + 30, 100)]
})

st.line_chart(future.set_index("Timeline"))

# ---------- Final AI Insight ----------
st.subheader("🤖 AI Insight")
st.info( f"{name}, based on your current skills and interest in {interest}, " f"the most promising path is **{career}**. " f"If you consistently study for **{hours} hours/day**, " f"you have a **{score}% probability** of reaching your target career within the next year." )

st.markdown("---")
st.caption("Built for Hackathon • FutureMirror AI Simulator")
