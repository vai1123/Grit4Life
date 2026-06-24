import streamlit as st
from datetime import date

st.set_page_config(
    page_title="GRIT for LIFE",
    page_icon="🏅",
    layout="wide"
)

# ----------------------------------------------------
# SPORT SKILLS
# ----------------------------------------------------

sports_skills = {

    "Badminton": [
        "Grip",
        "Footwork",
        "Strokes",
        "Serving"
    ],

    "Frisbee": [
        "Forehand Grip",
        "Backhand Grip",
        "Pancake Catch",
        "Hammer Throw"
    ],

    "Basketball": [
        "Dribbling",
        "Passing and Catching",
        "Scoring"
    ],

    "Football": [
        "Dribbling",
        "Passing and Trapping",
        "Scoring"
    ],

    "Floorball": [
        "Dribbling",
        "Passing and Trapping",
        "Scoring"
    ],

    "Table Tennis": [
        "Forehand Drive",
        "Forehand Push",
        "Backhand Drive",
        "Backhand Push"
    ],

    "Volleyball": [
        "Digging",
        "Serving",
        "Return the Serve",
        "Setting to Partner"
    ],

    "Rope Skipping": [
        "Basic Bounce",
        "Boxer Step",
        "High Knee",
        "Side Straddle",
        "Forward Straddle"
    ]
}

# ----------------------------------------------------
# HEADER
# ----------------------------------------------------

st.title("🏅 GRIT for LIFE")
st.subheader("Learn a Sport. Own the Journey.")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Learning Contract",
        "Weekly Learning Log",
        "Skill Tracker",
        "Progress Videos",
        "Final Reflection",
        "Teacher Feedback",
        "Certificate"
    ]
)

# ----------------------------------------------------
# HOME
# ----------------------------------------------------

if menu == "Home":

    st.header("Welcome to GRIT for LIFE")

    st.markdown("""
    Complete the following:

    ✅ Learning Contract

    ✅ Weekly Learning Logs

    ✅ Skill Tracker

    ✅ Progress Videos

    ✅ Final Reflection

    ✅ Teacher Feedback

    Complete all sections to earn your certificate.
    """)

# ----------------------------------------------------
# LEARNING CONTRACT
# ----------------------------------------------------

elif menu == "Learning Contract":

    st.header("Student Learning Contract")

    student_name = st.text_input(
        "Student Name"
    )

    student_class = st.text_input(
        "Class"
    )

    selected_sport = st.selectbox(
        "Selected Sport",
        list(sports_skills.keys())
    )

    contract_date = st.date_input(
        "Date",
        date.today()
    )

    st.subheader("A. My Motivation")

    motivation = st.text_area(
        "Why did I choose this sport?"
    )

    st.subheader("B. My Weekly Goals")

    goals = st.text_area(
        "List simple and realistic goals for Weeks 1–10."
    )

    st.subheader("C. My Practice Plan")

    practice_plan = st.text_area(
        "Where and how will I practise each week?"
    )

    st.subheader("D. How I Will Track My Progress")

    tracking = st.multiselect(
        "Choose your methods",
        [
            "Written Journal",
            "Video Journal"
        ]
    )

    st.subheader("E. Student Agreement")

    agreement = st.checkbox(
        "I agree to practise regularly and complete all requirements."
    )

    student_signature = st.text_input(
        "Student Signature"
    )

    st.subheader("Parent Acknowledgement")

    parent_name = st.text_input(
        "Parent Name"
    )

    parent_signature = st.text_input(
        "Parent Signature"
    )

    if st.button("Submit Contract"):
        st.success(
            "Learning Contract Submitted."
        )

# ----------------------------------------------------
# WEEKLY LOG
# ----------------------------------------------------

elif menu == "Weekly Learning Log":

    st.header("Weekly Learning Log")

    week = st.selectbox(
        "Week",
        range(1, 11)
    )

    st.progress(week / 10)

    selected_sport = st.selectbox(
        "Sport",
        list(sports_skills.keys())
    )

    skills_practised = st.multiselect(
        "Skills Practised This Week",
        sports_skills[selected_sport]
    )

    for session in [1, 2]:

        st.subheader(
            f"Practice Session {session}"
        )

        session_date = st.date_input(
            f"Date {session}",
            key=f"date{session}"
        )

        duration = st.number_input(
            f"Duration (minutes) {session}",
            0,
            300,
            key=f"duration{session}"
        )

        activity = st.text_input(
            f"Activity Practised {session}",
            key=f"activity{session}"
        )

        good = st.text_area(
            f"What went well? {session}",
            key=f"good{session}"
        )

        improve = st.text_area(
            f"What needs work? {session}",
            key=f"improve{session}"
        )

        challenge = st.text_area(
            f"One challenge I am facing {session}",
            key=f"challenge{session}"
        )

        next_session = st.text_area(
            f"Plan for next session {session}",
            key=f"next{session}"
        )

    st.subheader(
        "Optional Additional Session"
    )

    optional_notes = st.text_area(
        "Additional notes"
    )

    if st.button("Save Weekly Log"):
        st.success(
            f"Week {week} saved successfully."
        )

# ----------------------------------------------------
# SKILL TRACKER
# ----------------------------------------------------

elif menu == "Skill Tracker":

    st.header("Skill Tracker")

    selected_sport = st.selectbox(
        "Select Sport",
        list(sports_skills.keys())
    )

    st.subheader(
        "General Fitness Skills"
    )

    cardio = st.checkbox(
        "Improve muscular endurance (cardio)"
    )

    strength = st.checkbox(
        "Improve muscular strength (strength training)"
    )

    st.subheader(
        f"{selected_sport} Skills"
    )

    completed = 0

    for skill in sports_skills[selected_sport]:

        if st.checkbox(skill):
            completed += 1

    total = len(
        sports_skills[selected_sport]
    )

    progress = completed / total

    st.progress(progress)

    st.write(
        f"Skills Completed: {completed}/{total}"
    )

    if completed == total:
        st.success(
            "🏅 Sport Skills Master Badge Earned!"
        )

# ----------------------------------------------------
# VIDEO UPLOADS
# ----------------------------------------------------

elif menu == "Progress Videos":

    st.header(
        "Progress Videos / Demonstration"
    )

    week_video = st.selectbox(
        "Submission Week",
        [1, 5, 10]
    )

    upload = st.file_uploader(
        "Upload Video",
        type=["mp4", "mov", "avi"]
    )

    if upload:
        st.video(upload)

    if st.button("Submit Video"):
        st.success(
            f"Week {week_video} video submitted."
        )

# ----------------------------------------------------
# FINAL REFLECTION
# ----------------------------------------------------

elif menu == "Final Reflection":

    st.header(
        "Final Reflection"
    )

    learned = st.text_area(
        "1. What I learned during this programme"
    )

    challenges = st.text_area(
        "2. Challenges I faced and how I overcame them"
    )

    improvement = st.text_area(
        "3. How my skills improved"
    )

    future = st.text_area(
        "4. How I plan to continue with this sport"
    )

    word_count = len(
        (learned + challenges +
         improvement + future).split()
    )

    st.write(
        f"Word Count: {word_count}"
    )

    if st.button(
        "Submit Reflection"
    ):
        st.success(
            "Reflection submitted."
        )

# ----------------------------------------------------
# TEACHER FEEDBACK
# ----------------------------------------------------

elif menu == "Teacher Feedback":

    st.header(
        "Teacher Feedback"
    )

    week1 = st.checkbox(
        "Week 1 Video Completed"
    )

    week5 = st.checkbox(
        "Week 5 Video Completed"
    )

    week10 = st.checkbox(
        "Week 10 Video Completed"
    )

    comments = st.text_area(
        "Teacher Encouragement / Feedback"
    )

    completed = st.checkbox(
        "Programme Completed"
    )

    if st.button(
        "Save Feedback"
    ):
        st.success(
            "Feedback saved."
        )

# ----------------------------------------------------
# CERTIFICATE
# ----------------------------------------------------

elif menu == "Certificate":

    st.header(
        "Certificate of Completion"
    )

    cert_name = st.text_input(
        "Student Name"
    )

    cert_sport = st.selectbox(
        "Sport",
        list(sports_skills.keys())
    )

    st.markdown("---")

    st.markdown("# 🏅")

    st.markdown(
        "## GRIT for LIFE"
    )

    st.markdown(
        "### Certificate of Completion"
    )

    st.markdown(
        "'Show your grit, claim your kit.'"
    )

    st.markdown(
        f"### This certificate is presented to"
    )

    st.markdown(
        f"# {cert_name}"
    )

    st.markdown(
        "Congratulations on successfully completing the GRIT for LIFE Programme."
    )

    st.markdown(
        f"### Sport: {cert_sport}"
    )

    st.markdown("")

    st.markdown(
        "**MR ERNEST VAITHILINGAM**"
    )

    st.markdown(
        "HOD PE"
    )
