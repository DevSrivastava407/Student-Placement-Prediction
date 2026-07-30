# Import libraries
import streamlit as st
import pandas as pd
import joblib
from PIL import Image
import subprocess
import os
from datetime import datetime
from io import BytesIO
import matplotlib.pyplot as plt


# Load model
@st.cache_resource
def load_model(path="models/random_forest_model.pkl"):
    return joblib.load(path)

model = load_model()


# Page settings
st.set_page_config(
    page_title="Student Placement Prediction",
    page_icon="🎓",
    layout="wide"
)


def compute_quiz_score(answers: list) -> int:
    # answers are expected as integers 1..5; convert to 0..100
    if not answers:
        return 50
    avg = sum(answers) / len(answers)
    return int(round((avg - 1) / 4 * 100))


def get_improvement_recommendations(semester, cgpa, coding, softskill, internship, projects, backlogs, probability):
    recommendations = []

    if semester < 70:
        recommendations.append("Improve academic performance by revising regularly and practicing more exam-style questions.")
    if cgpa < 7.0:
        recommendations.append("Focus on boosting CGPA through stronger study habits and concept clarity.")
    if coding < 70:
        recommendations.append("Build coding confidence by practicing DSA, debugging, and writing cleaner programs.")
    if softskill < 70:
        recommendations.append("Work on communication, teamwork, and presentation skills to stand out in interviews.")
    if internship == 0:
        recommendations.append("Gain internship experience through short-term projects, internships, or campus opportunities.")
    if projects < 2:
        recommendations.append("Create more real-world projects to show practical skills and initiative.")
    if backlogs > 0:
        recommendations.append("Clear existing backlogs as soon as possible to improve your profile and confidence.")
    if probability < 70:
        recommendations.append("Increase placement readiness by combining stronger academics with project work and interview practice.")

    if not recommendations:
        recommendations.append("Your profile is already strong. Keep practicing, building projects, and staying consistent.")

    return recommendations


def build_professional_pdf_report(semester, cgpa, coding, softskill, internship, projects, backlogs, probability, prediction_label):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import landscape
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    from reportlab.platypus import Image as ReportLabImage

    recommendations = get_improvement_recommendations(
        semester, cgpa, coding, softskill, internship, projects, backlogs, probability
    )

    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape((14 * inch, 8.5 * inch)),
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=20,
        textColor=colors.HexColor("#1f4e79"),
        leading=24,
        spaceAfter=8,
    )
    subtitle_style = ParagraphStyle(
        "SubtitleStyle",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10,
        textColor=colors.HexColor("#4a4a4a"),
        leading=14,
        spaceAfter=10,
    )
    heading_style = ParagraphStyle(
        "HeadingStyle",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        textColor=colors.HexColor("#0f6cbd"),
        spaceAfter=6,
    )
    body_style = ParagraphStyle(
        "BodyStyle",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#2e2e2e"),
    )

    story = []
    story.append(Paragraph("Student Placement Report", title_style))
    story.append(Paragraph(f"Prepared for: {prediction_label} | Probability: {probability:.2f}%", subtitle_style))
    story.append(Paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", subtitle_style))

    summary_data = [
        ["Metric", "Value"],
        ["Semester %", f"{semester}"],
        ["CGPA", f"{cgpa:.1f}"],
        ["Coding Score", f"{coding}"],
        ["Soft Skill Score", f"{softskill}"],
        ["Internship", "Yes" if internship == 1 else "No"],
        ["Projects", f"{projects}"],
        ["Backlogs", f"{backlogs}"],
    ]
    table = Table(summary_data, colWidths=[2.6 * inch, 2.2 * inch], repeatRows=1)
    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f4e79")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 10),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d7d7d7")),
            ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#f8fbfe")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f4f8fc")]),
            ("ALIGN", (0, 0), (-1, -1), "LEFT"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("PADDING", (0, 0), (-1, -1), 6),
        ])
    )
    story.append(Spacer(1, 0.12 * inch))
    story.append(Paragraph("Key Student Profile", heading_style))
    story.append(table)

    story.append(Spacer(1, 0.18 * inch))
    story.append(Paragraph("Improvement Suggestions", heading_style))
    for item in recommendations:
        story.append(Paragraph(f"• {item}", body_style))

    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph("Performance Snapshot", heading_style))

    fig, ax = plt.subplots(figsize=(5.2, 2.4), dpi=160)
    metrics_to_plot = [semester, cgpa * 10, coding, softskill, projects * 10]
    labels = ["Semester", "CGPA", "Coding", "Soft Skills", "Projects"]
    colors_list = ["#2b7bbf", "#1e8e67", "#ff8a00", "#d64550", "#6c63ff"]
    ax.bar(labels, metrics_to_plot, color=colors_list, edgecolor="#2f3b4a")
    ax.set_ylim(0, 100)
    ax.set_ylabel("Score")
    ax.set_title("Profile Snapshot")
    ax.grid(axis="y", linestyle="--", alpha=0.25)
    plt.tight_layout()

    chart_buffer = BytesIO()
    fig.savefig(chart_buffer, format="png", bbox_inches="tight")
    plt.close(fig)
    chart_buffer.seek(0)
    story.append(ReportLabImage(chart_buffer, width=5.3 * inch, height=2.6 * inch))

    doc.build(story)
    return buffer.getvalue()


# Theme selector and header (light, professional style)
# Provide a simple sidebar control to choose theme
theme_choice = st.sidebar.radio("Theme", ["Light", "Dark"], index=0)


def get_theme_css(light: bool = True) -> str:
    # Provide robust styling for both light and dark appearances so text and widgets remain readable.
    if light:
        fg = "#0b1a2b"
        bg = "#f4f6f8"
        card_bg = "#ffffff"
    else:
        fg = "#e6eef8"
        bg = "#0b0f14"
        card_bg = "#0f1113"

    return f"""
    <style>
    /* Page background */
    .stApp {{
        background: {bg};
        color: {fg};
        font-family: 'Segoe UI', Roboto, Arial, sans-serif;
    }}
    /* Header card */
    .app-header {{
        background: linear-gradient(90deg, {card_bg}, #f8fafc);
        border-radius: 12px;
        padding: 28px;
        box-shadow: 0 6px 18px rgba(12,24,40,0.08);
        margin-bottom: 18px;
    }}
    .app-title {{ font-size:32px; font-weight:700; color:{fg}; }}
    .app-sub {{ color: {fg}; margin-top:6px; opacity:0.9; }}
    .card {{ background: {card_bg}; border-radius:10px; padding:18px; box-shadow: 0 6px 18px rgba(12,24,40,0.04); }}
    .metric {{ font-weight:600; }}
    /* Ensure all text is readable */
    .stApp, .stApp * {{ color: {fg} !important; }}
    /* Buttons */
    button, div.stButton>button, input[type=submit] {{
        background: linear-gradient(90deg,#2b7bbf,#1f6ab3) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 6px 12px !important;
        box-shadow: 0 6px 14px rgba(43,123,191,0.12) !important;
    }}
    /* Inputs, selects, number inputs */
    input, textarea, select, .stNumberInput, .stTextInput {{
        background: {card_bg} !important;
        color: {fg} !important;
        border-radius: 8px !important;
        border: 1px solid rgba(0,0,0,0.06) !important;
    }}
    /* Slider thumb and track visibility */
    input[type=range] {{
        accent-color: #ff5964;
    }}
    /* Tabs (top tab labels) */
    [role="tab"] {{
        color: {fg} !important;
        background: transparent !important;
    }}
    [role="tab"][aria-selected="true"] {{
        color: #d23a3a !important;
        border-bottom-color: #d23a3a !important;
    }}
    /* Expander headers */
    .stExpander > button, .streamlit-expanderHeader, details > summary {{
        color: {fg} !important;
    }}
    /* Metrics and values */
    .stMetric, .stMetricValue, .stMetricDelta, .stMetricLabel, .stMetric > div {{
        color: {fg} !important;
    }}
    /* Make sure container backgrounds don't hide widgets */
    .stBlock, .stMarkdown, .stExpander, .stForm {{
        background: transparent !important;
    }}
    /* Ensure small text and labels are visible */
    label, .stText, .stMarkdown {{ color: {fg} !important; }}
    </style>
    """


# Inject theme CSS early
st.markdown(get_theme_css(theme_choice == "Light"), unsafe_allow_html=True)

# Render a styled header using HTML so CSS applies consistently
header_html = f"""
<div class="app-header">
    <div style="display:flex;align-items:center;gap:18px;">
        <div style="width:96px;height:96px;border-radius:12px;background:#2b7bbf;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(43,123,191,0.2)">
            <svg width="48" height="48" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M12 2L2 7l10 5 10-5-10-5z" fill="#fff"/>
                <path d="M2 17l10 5 10-5" stroke="#fff" stroke-opacity="0.6" stroke-width="0.8"/>
                <path d="M2 12l10 5 10-5" stroke="#fff" stroke-opacity="0.8" stroke-width="0.8"/>
            </svg>
        </div>
        <div>
            <div class="app-title">🎓 Student Placement Predictor</div>
            <div class="app-sub">Predict placement chances using a Random Forest model — now with quick quizzes</div>
        </div>
    </div>
</div>
"""
st.markdown(header_html, unsafe_allow_html=True)
st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)


# Layout with tabs for a cleaner, non-scrolling UI
tab1, tab2, tab3 = st.tabs(["Predict", "Quick Tests", "About"])

with tab2:
    st.header("Quick 5-question Tests")
    st.write("Each test has 5 short questions. Choose how well each statement describes you (1=Low, 5=High).")

    with st.expander("Soft Skills Test", expanded=True):
        with st.form(key="soft_form"):
            s1 = st.radio("1. I communicate clearly in group settings.", [1, 2, 3, 4, 5], horizontal=True)
            s2 = st.radio("2. I handle feedback constructively.", [1, 2, 3, 4, 5], horizontal=True)
            s3 = st.radio("3. I collaborate well with teammates.", [1, 2, 3, 4, 5], horizontal=True)
            s4 = st.radio("4. I manage time effectively.", [1, 2, 3, 4, 5], horizontal=True)
            s5 = st.radio("5. I adapt to new situations quickly.", [1, 2, 3, 4, 5], horizontal=True)
            submit_soft = st.form_submit_button("Record Soft Skills Score")
        if submit_soft:
            st.session_state["soft_score"] = compute_quiz_score([s1, s2, s3, s4, s5])
            st.success(f"Soft skills score saved: {st.session_state['soft_score']} / 100")

    with st.expander("Coding Test", expanded=True):
        with st.form(key="code_form"):
            c1 = st.radio("1. I can debug code efficiently.", [1, 2, 3, 4, 5], horizontal=True)
            c2 = st.radio("2. I understand data structures basics.", [1, 2, 3, 4, 5], horizontal=True)
            c3 = st.radio("3. I can write clean, readable code.", [1, 2, 3, 4, 5], horizontal=True)
            c4 = st.radio("4. I can implement algorithms for common problems.", [1, 2, 3, 4, 5], horizontal=True)
            c5 = st.radio("5. I use testing or checks when coding.", [1, 2, 3, 4, 5], horizontal=True)
            submit_code = st.form_submit_button("Record Coding Score")
        if submit_code:
            st.session_state["coding_score"] = compute_quiz_score([c1, c2, c3, c4, c5])
            st.success(f"Coding score saved: {st.session_state['coding_score']} / 100")

    st.markdown("---")
    st.info("You can use these recorded scores in the Predict tab or provide manual values there.")

with tab1:
    st.header("Predict Placement")

    left, right = st.columns([2, 1])
    with left:
        # Student details form
        with st.form(key="predict_form"):
            semester = st.number_input("Semester Percentage", min_value=0, max_value=100, value=70)
            cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=7.0, step=0.1)

            use_quiz = st.checkbox("Use recorded quiz scores for Coding & Soft Skills (from Quick Tests)")

            if use_quiz and "coding_score" in st.session_state and "soft_score" in st.session_state:
                coding = st.session_state["coding_score"]
                softskill = st.session_state["soft_score"]
                st.metric("Coding (from test)", f"{coding}/100")
                st.metric("Soft Skills (from test)", f"{softskill}/100")
            else:
                coding = st.slider("Coding Score", 0, 100, 50)
                softskill = st.slider("Soft Skill Score", 0, 100, 50)

            internship = st.selectbox("Internship", ["Yes", "No"])
            projects = st.number_input("Projects", min_value=0, max_value=10, value=1)
            backlogs = st.number_input("Backlogs", min_value=0, max_value=10, value=0)

            submit = st.form_submit_button("Predict Placement")
            

    with right:
        st.markdown("**Model Info**")
        st.write("Random Forest classifier trained on student data")
        st.markdown("---")
        st.write("Instructions:")
        st.write("- You can take the Quick Tests and then return here to use those scores.")
        st.write("- Or provide manual scores using sliders.")

    if submit:
        internship_value = 1 if internship == "Yes" else 0

        input_data = pd.DataFrame([{
            "Semester_Percentage": semester,
            "CGPA": cgpa,
            "Coding_Score": coding,
            "SoftSkill_Score": softskill,
            "Internship": internship_value,
            "Projects": projects,
            "Backlogs": backlogs
        }])

        prediction = model.predict(input_data)
        probability = model.predict_proba(input_data)

        # Visual result
        prob_pct = round(probability[0][1] * 100, 2)
        if prediction[0] == 1:
            st.success("🎉 Congratulations — High Chances of Placement")
        else:
            st.error("❌ Low Chances of Placement")

        st.subheader("Placement Probability")
        st.progress(int(prob_pct))
        st.write(f"**{prob_pct}%** chance of placement")

        st.markdown("---")
        st.subheader("What needs improvement?")
        improvement_recommendations = get_improvement_recommendations(
            semester,
            cgpa,
            coding,
            softskill,
            internship_value,
            projects,
            backlogs,
            prob_pct,
        )
        for item in improvement_recommendations:
            st.write(f"- {item}")

        prediction_label = "High Chances of Placement" if prediction[0] == 1 else "Low Chances of Placement"
        report_content = build_professional_pdf_report(
            semester,
            cgpa,
            coding,
            softskill,
            internship_value,
            projects,
            backlogs,
            prob_pct,
            prediction_label,
        )
        st.download_button(
            label="Download professional PDF report",
            data=report_content,
            file_name="student_placement_report.pdf",
            mime="application/pdf",
        )

        # Show a small breakdown
        st.markdown("---")
        c1, c2, c3 = st.columns(3)
        c1.metric("Semester %", f"{semester}")
        c2.metric("CGPA", f"{cgpa}")
        c3.metric("Projects", f"{projects}")

with tab3:
    st.header("About")
    st.write("This app predicts student placement using a Random Forest model. The quick tests provide a lightweight way to estimate coding and soft skills.")
    st.write("If you'd like a different look or additional visualizations, tell me what style you prefer (cards, dark theme, brand colors, etc.).")

    st.markdown("---")
    st.write("Run the project helper script located at `run_project.bat`.")

    def run_project_bat():
        bat_path = os.path.join(os.getcwd(), "run_project.bat")
        if not os.path.exists(bat_path):
            return False, f"File not found: {bat_path}"
        try:
            # Run the .bat and capture output
            completed = subprocess.run(["cmd", "/c", bat_path], capture_output=True, text=True, cwd=os.getcwd())
            out = completed.stdout
            err = completed.stderr
            if completed.returncode == 0:
                return True, out if out.strip() else "Completed successfully (no output)."
            else:
                return False, f"Exit {completed.returncode}\nSTDOUT:\n{out}\nSTDERR:\n{err}"
        except Exception as e:
            return False, str(e)

    if st.button("Run Project (run_project.bat)"):
        with st.spinner("Running run_project.bat..."):
            ok, result = run_project_bat()
        if ok:
            st.success("Script finished successfully")
            with st.expander("Show output", expanded=True):
                st.code(result)
        else:
            st.error("Script failed — see details")
            with st.expander("Show error output", expanded=True):
                st.code(result)
