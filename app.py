from datetime import datetime

import streamlit as st


st.set_page_config(
    page_title="Fatima Zahra | Aspiring Applied AI Engineer",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)


NAME = "Fatima Zahra"
SEMESTER = "3rd Semester"
GITHUB = "https://github.com/fzkpitafi-tech"
LINKEDIN = "https://www.linkedin.com/in/fatima-zahra-141360437"
CURRENT_YEAR = datetime.now().year


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    :root {
        --bg: #07111f;
        --panel: rgba(13, 28, 48, 0.72);
        --line: rgba(121, 185, 255, 0.16);
        --text: #ecf6ff;
        --muted: #9eb2c8;
        --cyan: #56e0ff;
        --blue: #6e8cff;
    }

    .stApp {
        background:
            radial-gradient(circle at 83% 9%, rgba(47, 114, 255, .16), transparent 28%),
            radial-gradient(circle at 5% 40%, rgba(0, 222, 255, .08), transparent 25%),
            var(--bg);
        color: var(--text);
        font-family: 'DM Sans', sans-serif;
    }

    .block-container {
        max-width: 1180px;
        padding: 1.2rem 2rem 4rem;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        display: none;
    }

    .hero,
    .section {
        scroll-margin-top: 24px;
    }

    .nav {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 8px 0 52px;
    }

    .brand {
        color: var(--text);
        font-family: 'Space Grotesk';
        font-weight: 700;
        letter-spacing: .08em;
        font-size: 1.05rem;
    }

    .brand span {
        color: var(--cyan);
    }

    .navlinks {
        display: flex;
        gap: 22px;
        flex-wrap: wrap;
        justify-content: flex-end;
    }

    .navlinks a,
    .social a {
        color: var(--muted);
        text-decoration: none;
        font-size: .88rem;
        transition: color .2s ease;
    }

    .navlinks a:hover,
    .social a:hover {
        color: var(--cyan);
    }

    .eyebrow {
        color: var(--cyan);
        font-size: .78rem;
        letter-spacing: .18em;
        text-transform: uppercase;
        font-weight: 700;
    }

    h1,
    h2,
    h3 {
        font-family: 'Space Grotesk', sans-serif;
        color: var(--text) !important;
    }

    h1 {
        font-size: clamp(2.7rem, 7vw, 5.8rem) !important;
        line-height: .98 !important;
        margin: 14px 0 22px !important;
        letter-spacing: -.06em;
    }

    h2 {
        font-size: clamp(2rem, 4vw, 3.4rem) !important;
        letter-spacing: -.045em;
        margin: 0 0 14px !important;
    }

    h3 {
        font-size: 1.15rem !important;
        margin-bottom: 8px !important;
    }

    p,
    li {
        color: var(--muted);
        line-height: 1.75;
    }

    .hero-copy {
        max-width: 650px;
        font-size: 1.12rem;
    }

    .gradient {
        background: linear-gradient(100deg, var(--text), var(--cyan));
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }

    .hero-card {
        min-height: 370px;
        display: grid;
        place-items: center;
        position: relative;
        overflow: hidden;
        border: 1px solid var(--line);
        border-radius: 30px;
        background: linear-gradient(
            145deg,
            rgba(20, 53, 90, .72),
            rgba(7, 17, 31, .35)
        );
        box-shadow: 0 28px 90px rgba(0, 0, 0, .25);
    }

    .hero-card:before {
        content: '';
        position: absolute;
        width: 260px;
        height: 260px;
        border-radius: 50%;
        border: 1px solid rgba(86, 224, 255, .32);
        box-shadow:
            0 0 0 22px rgba(86, 224, 255, .04),
            0 0 0 46px rgba(86, 224, 255, .03);
    }

    .monogram {
        position: relative;
        z-index: 1;
        font-family: 'Space Grotesk';
        font-weight: 700;
        font-size: 6.2rem;
        letter-spacing: -.15em;
        padding-right: .15em;
        color: var(--text);
        text-shadow: 0 0 35px rgba(86, 224, 255, .5);
    }

    .monogram small {
        display: block;
        font: 500 .78rem 'DM Sans';
        letter-spacing: .26em;
        color: var(--cyan);
        text-align: center;
        margin-top: -10px;
    }

    .btn {
        display: inline-block;
        padding: 13px 19px;
        border-radius: 12px;
        text-decoration: none;
        font-weight: 700;
        font-size: .92rem;
        margin: 22px 10px 0 0;
        transition: transform .2s ease, box-shadow .2s ease;
    }

    .btn:hover {
        transform: translateY(-2px);
    }

    .btn-primary {
        color: #04101d;
        background: linear-gradient(100deg, var(--cyan), #a5f5ff);
        box-shadow: 0 8px 26px rgba(86, 224, 255, .2);
    }

    .btn-secondary {
        color: var(--text);
        border: 1px solid var(--line);
        background: rgba(255, 255, 255, .04);
    }

    .social {
        display: flex;
        gap: 18px;
        margin-top: 28px;
    }

    .section {
        padding: 105px 0 0;
    }

    .section-label {
        color: var(--cyan);
        font-family: 'Space Grotesk';
        font-size: .85rem;
        font-weight: 700;
        letter-spacing: .14em;
        text-transform: uppercase;
        margin-bottom: 16px;
    }

    .panel,
    .skill,
    .project,
    .timeline {
        height: 100%;
        border: 1px solid var(--line);
        border-radius: 20px;
        background: var(--panel);
        padding: 26px;
        backdrop-filter: blur(10px);
    }

    .panel strong,
    .skill strong {
        color: var(--text);
    }

    .skill {
        min-height: 205px;
    }

    .skill ul {
        padding-left: 19px;
        margin-bottom: 0;
    }

    .skill li {
        margin: 5px 0;
    }

    .project {
        text-align: center;
        padding: 48px 26px;
    }

    .project-icon {
        width: 58px;
        height: 58px;
        display: grid;
        place-items: center;
        margin: 0 auto 17px;
        border-radius: 16px;
        color: var(--cyan);
        border: 1px solid rgba(86, 224, 255, .28);
        background: rgba(86, 224, 255, .08);
        font-size: 1.5rem;
    }

    .timeline {
        position: relative;
        overflow: hidden;
    }

    .timeline:after {
        content: '';
        position: absolute;
        top: 0;
        right: 0;
        width: 42%;
        height: 100%;
        background: linear-gradient(
            140deg,
            transparent,
            rgba(86, 224, 255, .08)
        );
        pointer-events: none;
    }

    .milestone {
        border-left: 2px solid var(--cyan);
        padding-left: 18px;
        margin-top: 25px;
    }

    .milestone span {
        color: var(--cyan);
        font-size: .82rem;
        font-weight: 700;
        letter-spacing: .1em;
    }

    .footer {
        border-top: 1px solid var(--line);
        margin-top: 105px;
        padding-top: 25px;
        display: flex;
        justify-content: space-between;
        gap: 15px;
        flex-wrap: wrap;
    }

    .footer p {
        margin: 0;
        font-size: .88rem;
    }

    @media (max-width: 800px) {
        .nav {
            align-items: flex-start;
            gap: 15px;
            flex-direction: column;
        }

        .navlinks {
            justify-content: flex-start;
            gap: 13px;
        }

        .hero-card {
            min-height: 280px;
            margin-top: 28px;
        }

        .section {
            padding-top: 75px;
        }

        .block-container {
            padding-left: 1.2rem;
            padding-right: 1.2rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    f"""
    <div class="nav">
        <div class="brand"><span>FZ</span> / PORTFOLIO</div>

        <div class="navlinks">
            <a href="#home">Home</a>
            <a href="#about">About</a>
            <a href="#skills">Skills</a>
            <a href="#projects">Projects</a>
            <a href="#education">Education</a>
            <a href="#vision">Vision</a>
            <a href="#contact">Contact</a>
        </div>
    </div>

    <div id="home" class="hero">
        <div class="hero-copy">
            <div class="eyebrow">
                Artificial Intelligence · Student · Builder
            </div>

            <h1>Fatima <span class="gradient">Zahra</span></h1>

            <h3>Aspiring Applied AI Engineer</h3>

            <p>
                Exploring Artificial Intelligence, building intelligent systems,
                and turning innovative ideas into meaningful solutions.
            </p>

            <a class="btn btn-primary" href="#projects">
                View My Projects
            </a>

            <a class="btn btn-secondary" href="#contact">
                Let's Connect
            </a>

            <div class="social">
                <a href="{GITHUB}" target="_blank" rel="noopener noreferrer">
                    ↗ GitHub
                </a>

                <a href="{LINKEDIN}" target="_blank" rel="noopener noreferrer">
                    ↗ LinkedIn
                </a>
            </div>
        </div>

        <div class="hero-card">
            <div class="monogram">
                FZ
                <small>INTELLIGENCE MEETS INNOVATION</small>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div id="about" class="section">
        <div class="section-label">01 — About</div>

        <h2>
            Building a foundation for
            <span class="gradient">what's next.</span>
        </h2>
    </div>

    <div class="panel">
        <p>
            Fatima Zahra is a BS Artificial Intelligence student at Bahauddin
            Zakariya University (BZU), Multan, Pakistan. She is interested in
            Artificial Intelligence, intelligent systems, software design,
            data modeling and practical problem-solving.
        </p>

        <p>
            Her ambition is to become an Applied AI Engineer by 2029 and
            eventually build impactful AI-powered solutions and businesses
            as a future AI Entrepreneur.
        </p>
    </div>

    <div id="skills" class="section">
        <div class="section-label">02 — Skills & Learning Areas</div>

        <h2>
            Curiosity with a
            <span class="gradient">technical direction.</span>
        </h2>
    </div>
    """,
    unsafe_allow_html=True,
)


skill_columns = st.columns(4)

skills = [
    (
        "Programming Foundations",
        [
            "C++",
            "Programming Fundamentals",
            "Data Structures and Algorithms",
        ],
    ),
    (
        "Artificial Intelligence",
        [
            "Artificial Intelligence Fundamentals",
            "Search Algorithms",
            "Problem Solving",
            "Introduction to Intelligent Systems",
        ],
    ),
    (
        "Computer Science Foundations",
        [
            "Database Management Systems",
            "Discrete Structures",
            "Digital Logic Design",
            "Computer Networks",
            "Probability and Statistics",
        ],
    ),
    (
        "Design & Development Interests",
        [
            "Software Design",
            "Data Modeling",
            "Prompt Engineering",
            "Automation",
            "Web Development Fundamentals",
        ],
    ),
]

for column, (title, items) in zip(skill_columns, skills):
    with column:
        items_html = "".join(f"<li>{item}</li>" for item in items)

        st.markdown(
            f"""
            <div class="skill">
                <h3>{title}</h3>
                <ul>{items_html}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )


st.markdown(
    f"""
    <div id="projects" class="section">
        <div class="section-label">03 — Projects</div>

        <h2>
            Projects are
            <span class="gradient">coming soon.</span>
        </h2>
    </div>

    <div class="project">
        <div class="project-icon">⌁</div>

        <h3>A space for meaningful work in progress</h3>

        <p>
            Fatima has not uploaded projects to GitHub yet. This section is
            ready to be updated when real projects are available.
        </p>

        <a
            class="btn btn-secondary"
            href="{GITHUB}"
            target="_blank"
            rel="noopener noreferrer"
        >
            Visit GitHub ↗
        </a>
    </div>

    <div id="education" class="section">
        <div class="section-label">04 — Education</div>

        <h2>
            Learning the systems behind
            <span class="gradient">intelligence.</span>
        </h2>
    </div>

    <div class="panel">
        <h3>Bahauddin Zakariya University (BZU)</h3>

        <p>
            <strong>BS Artificial Intelligence</strong><br>
            Multan, Pakistan<br>
            {SEMESTER}
        </p>
    </div>

    <div id="vision" class="section">
        <div class="section-label">05 — Career Vision</div>

        <h2>
            Applied AI Engineer
            <span class="gradient">by 2029.</span>
        </h2>
    </div>

    <div class="timeline">
        <p>
            Fatima's vision is to build practical AI solutions, develop
            intelligent systems, apply AI to real-world problems, explore
            AI entrepreneurship, and create technology that delivers
            meaningful impact.
        </p>

        <div class="milestone">
            <span>LONG-TERM DIRECTION</span>

            <p>
                Become an Applied AI Engineer and eventually build impactful
                AI-powered solutions and businesses.
            </p>
        </div>
    </div>

    <div id="contact" class="section">
        <div class="section-label">06 — Contact</div>

        <h2>
            Let's connect and
            <span class="gradient">build forward.</span>
        </h2>
    </div>

    <div class="panel">
        <p>
            Interested in following Fatima's journey in Artificial Intelligence?
            Connect with her through the links below.
        </p>

        <div class="social">
            <a
                href="{LINKEDIN}"
                target="_blank"
                rel="noopener noreferrer"
            >
                LinkedIn ↗
            </a>

            <a
                href="{GITHUB}"
                target="_blank"
                rel="noopener noreferrer"
            >
                GitHub ↗
            </a>
        </div>
    </div>

    <div class="footer">
        <p>
            {NAME} | Where Intelligence Meets Innovation.
        </p>

        <p>
            © {CURRENT_YEAR} {NAME}
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
