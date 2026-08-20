import streamlit as st
from pathlib import Path
from config import *


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title=f"{NAME} | Data Scientist",
    page_icon="📊",
    layout="wide",
)


# =========================================================
# CSS
# =========================================================

st.html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: Inter, sans-serif;
}

.stApp {
    background: #0b1020;
    color: #e8ecf4;
}

.block-container {
    max-width: 1180px;
    padding: 2rem 2rem 3rem;
}


/* HERO */

.hero-badge {
    display: inline-block;
    padding: 7px 14px;
    border: 1px solid #334155;
    border-radius: 999px;
    color: #a5b4fc;
    background: #11182b;
    font-size: 0.85rem;
    font-weight: 600;
}

.hero-title {
    font-size: clamp(2.7rem, 6vw, 5rem);
    line-height: 1;
    margin: 1rem 0 0.8rem;
    font-weight: 800;
    letter-spacing: -0.04em;
}

.gradient {
    background: linear-gradient(
        90deg,
        #818cf8,
        #38bdf8,
        #2dd4bf
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-role {
    font-size: 1.4rem;
    font-weight: 600;
    color: #d7def0;
    margin-bottom: 0.5rem;
}

.hero-subtitle {
    font-size: 1.15rem;
    color: #aab4c8;
    max-width: 760px;
    line-height: 1.8;
}


/* SECTION */

.section-title {
    font-size: 2rem;
    font-weight: 800;
    margin-top: 3rem;
    margin-bottom: 0.4rem;
    color: #f1f5f9;
}

.section-subtitle {
    color: #8e9bb1;
    margin-bottom: 1.5rem;
}


/* CARDS */

.card {
    background: #11182b;
    border: 1px solid #26324a;
    border-radius: 18px;
    padding: 1.4rem;
    box-sizing: border-box;
    height: 100%;
}

.card-title {
    font-size: 1.35rem;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 0.8rem;
}

.card-text {
    color: #aab4c8;
    line-height: 1.7;
}


/* SKILLS */

.skill-category {
    font-size: 1rem;
    font-weight: 700;
    color: #f1f5f9;
    margin-top: 1.2rem;
    margin-bottom: 0.5rem;
}

.skill {
    display: inline-block;
    padding: 8px 12px;
    margin: 5px 4px 5px 0;
    border-radius: 10px;
    background: #11182b;
    border: 1px solid #2a3852;
    color: #d7def0;
    font-size: 0.9rem;
}


/* PROJECTS */

.project-card {
    background: #11182b;
    border: 1px solid #26324a;
    border-radius: 18px;
    padding: 1.4rem;
    min-height: 250px;
    box-sizing: border-box;
}

.project-title {
    font-size: 1.3rem;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 0.8rem;
}

.project-description {
    color: #aab4c8;
    line-height: 1.65;
}

.project-tech {
    color: #93c5fd;
    font-size: 0.88rem;
    line-height: 1.6;
}


/* CERTIFICATIONS */

.certification {
    background: #11182b;
    border: 1px solid #26324a;
    border-radius: 14px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.7rem;
    color: #d7def0;
}


/* EDUCATION */

.education-card {
    background: #11182b;
    border: 1px solid #26324a;
    border-radius: 18px;
    padding: 1.3rem;
}

.education-title {
    font-size: 1.3rem;
    font-weight: 700;
    color: #f1f5f9;
}

.education-details {
    color: #aab4c8;
    margin-top: 0.5rem;
}


/* FOOTER */

.footer {
    text-align: center;
    color: #6f7d94;
    padding: 3rem 0 1rem;
    font-size: 0.9rem;
}

</style>
""")


# =========================================================
# HERO
# =========================================================

st.html(f"""
<div class="hero-badge">
    OPEN TO DATA SCIENCE OPPORTUNITIES
</div>

<div class="hero-title">
    Hi, I’m <span class="gradient">{NAME}</span>.
</div>

<div class="hero-role">
    {ROLE}
</div>

<div class="hero-subtitle">
    {TAGLINE}<br>
    {LOCATION}
</div>
""")

st.write("")


# =========================================================
# HERO BUTTONS
# =========================================================

c1, c2, c3 = st.columns(3)

with c1:
    st.link_button(
        "LinkedIn ↗",
        LINKEDIN,
        use_container_width=True
    )

with c2:
    st.link_button(
        "GitHub ↗",
        GITHUB,
        use_container_width=True
    )

with c3:

    resume_path = Path(RESUME_FILE)

    if resume_path.exists():

        st.download_button(
            "Download Resume ↓",
            resume_path.read_bytes(),
            file_name=resume_path.name,
            use_container_width=True
        )

    else:

        st.caption(
            "Resume PDF not found in assets folder."
        )


# =========================================================
# ABOUT ME
# =========================================================

st.html("""
<div class="section-title">
    About Me
</div>

<div class="section-subtitle">
    A little about my journey and what I build.
</div>
""")


a, b = st.columns([1.5, 1])


with a:

    st.html(f"""
    <div class="card">
        <div class="card-text">
            {ABOUT}
        </div>
    </div>
    """)


with b:

    st.html("""
    <div class="card">

        <div class="card-title">
            What I bring
        </div>

        <div class="card-text">
            <p>✓ Strong Python & SQL foundation</p>
            <p>✓ End-to-end ML experience</p>
            <p>✓ Deep Learning & NLP exposure</p>
            <p>✓ RAG / Generative AI fundamentals</p>
            <p>✓ Model evaluation & deployment</p>
        </div>

    </div>
    """)


# =========================================================
# SKILLS
# =========================================================

st.html("""
<div class="section-title">
    Skills
</div>

<div class="section-subtitle">
    Technologies and concepts I work with.
</div>
""")


for category, skills in SKILLS.items():

    st.html(
        f"""
        <div class="skill-category">
            {category}
        </div>
        """
    )

    skills_html = "".join(
        f'<span class="skill">{skill}</span>'
        for skill in skills
    )

    st.html(skills_html)


# =========================================================
# PROJECTS
# =========================================================

st.html("""
<div class="section-title">
    Featured Projects
</div>

<div class="section-subtitle">
    Selected end-to-end Data Science and AI projects.
</div>
""")


for i in range(0, len(PROJECTS), 2):

    cols = st.columns(2)

    for j, project in enumerate(PROJECTS[i:i + 2]):

        with cols[j]:

            st.html(f"""
            <div class="project-card">

                <div class="project-title">
                    {project['title']}
                </div>

                <div class="project-description">
                    {project['description']}
                </div>

                <br>

                <div class="project-tech">
                    <b>Tech:</b> {project['tech']}
                </div>

            </div>
            """)

            st.metric(
                label=project["metric_label"],
                value=project["metric"]
            )

            if project.get("github"):

                if "your-github-username" not in project["github"]:

                    st.link_button(
                        "View Project on GitHub ↗",
                        project["github"],
                        use_container_width=True
                    )

            elif project.get("demo"):

                st.link_button(
                    "View Live Demo ↗",
                    project["demo"],
                    use_container_width=True
                )

    st.write("")


# =========================================================
# CERTIFICATIONS
# =========================================================

st.html("""
<div class="section-title">
    Certifications
</div>

<div class="section-subtitle">
    Professional learning and credentials.
</div>
""")


for certification in CERTIFICATIONS:

    st.html(f"""
    <div class="certification">
        ✓ {certification}
    </div>
    """)


# =========================================================
# EDUCATION
# =========================================================

st.html("""
<div class="section-title">
    Education
</div>

<div class="section-subtitle">
    Academic and professional learning.
</div>
""")


for education in EDUCATION:

    st.html(f"""
    <div class="education-card">

        <div class="education-title">
            {education['title']}
        </div>

        <div class="education-details">
            {education['details']}
        </div>

    </div>
    """)


# =========================================================
# CONTACT
# =========================================================

st.html("""
<div class="section-title">
    Let’s Connect
</div>

<div class="section-subtitle">
    Interested in Data Science, Machine Learning, NLP or AI opportunities?
</div>
""")


c1, c2 = st.columns(2)


with c1:

    st.html(f"""
    <div class="card">

        <div class="card-title">
            📧 Email
        </div>

        <div class="card-text">
            {EMAIL}
        </div>

    </div>
    """)


with c2:

    st.html(f"""
    <div class="card">

        <div class="card-title">
            💼 LinkedIn
        </div>

        <div class="card-text">
            Connect with me professionally.
        </div>

    </div>
    """)

st.write("")

st.link_button(
    "Visit LinkedIn ↗",
    LINKEDIN
)


# =========================================================
# FOOTER
# =========================================================

st.html("""
<div class="footer">
    Built with Python & Streamlit · © 2026 Valli Leela
</div>
""")