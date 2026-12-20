<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Surya Yadav. Python Backend Developer, Software Engineer, AI and Machine Learning.">
</p>

<h1 align="center">Hi, I'm Surya Yadav</h1>

<p align="center"><b>Python Backend Developer | Software Engineer | AI &amp; Machine Learning Enthusiast</b></p>

<p align="center">
  <a href="https://suryaportfolio-murex.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-1D4ED8?style=for-the-badge" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/surya-yadav-b51007218/"><img src="https://img.shields.io/badge/LinkedIn-1D4ED8?style=for-the-badge" alt="LinkedIn"></a>
  <a href="mailto:suryayadav222003@gmail.com"><img src="https://img.shields.io/badge/Email-1D4ED8?style=for-the-badge" alt="Email"></a>
  <a href="#contact"><img src="https://img.shields.io/badge/Open_to_work-15803D?style=for-the-badge" alt="Open to work"></a>
</p>

I build REST APIs and real-time web applications with Python and FastAPI, backed by PostgreSQL or MongoDB, and I can take a feature through to a React interface. I'm based in Gurugram, India.

**I'm actively exploring opportunities in Python Backend Development, Software Engineering and AI-driven application development.** I can join immediately.

## About me

- **Experience:** Associate Software Developer (Python) at Dynasas, Gurugram, October 2025 to December 2026. I built backend components and REST APIs with FastAPI, worked on real-time data over WebSockets and Kafka, and helped build signal views such as FFT spectrum, waterfall and spectrogram.
- **Data:** Data Analyst Intern at Analytics Career Connect, July to September 2025. I cleaned and explored data with Python, Pandas and SQL, and built reports in Power BI and Excel.
- **Machine learning:** I train and serve small scikit-learn models, such as churn and house-price prediction in Streamlit. I'm building this side up from a backend base.
- **Open source:** My code is public here, and my job-search tool builds on an open-source project. I'd like to contribute more to Python projects.
- **Education:** B.Tech in Computer Science, IKGPTU, 2020 to 2024.

## Skills

| Area | What I use |
|---|---|
| Programming | ![Python](https://img.shields.io/badge/Python-13294B?logo=python&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-13294B?logo=javascript&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-13294B?logo=typescript&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-13294B) |
| Backend | ![FastAPI](https://img.shields.io/badge/FastAPI-13294B?logo=fastapi&logoColor=white) ![REST APIs](https://img.shields.io/badge/REST_APIs-13294B) ![WebSockets](https://img.shields.io/badge/WebSockets-13294B) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-13294B?logo=sqlalchemy&logoColor=white) ![Django](https://img.shields.io/badge/Django-13294B?logo=django&logoColor=white) ![Kafka](https://img.shields.io/badge/Kafka-13294B?logo=apachekafka&logoColor=white) |
| Frontend | ![React](https://img.shields.io/badge/React-13294B?logo=react&logoColor=white) ![Next.js](https://img.shields.io/badge/Next.js-13294B?logo=nextdotjs&logoColor=white) ![HTML](https://img.shields.io/badge/HTML-13294B?logo=html5&logoColor=white) ![CSS](https://img.shields.io/badge/CSS-13294B) ![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-13294B?logo=tailwindcss&logoColor=white) |
| Databases | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13294B?logo=postgresql&logoColor=white) ![MySQL](https://img.shields.io/badge/MySQL-13294B?logo=mysql&logoColor=white) ![MongoDB](https://img.shields.io/badge/MongoDB-13294B?logo=mongodb&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-13294B?logo=redis&logoColor=white) |
| Data and ML | ![NumPy](https://img.shields.io/badge/NumPy-13294B?logo=numpy&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-13294B?logo=pandas&logoColor=white) ![Matplotlib](https://img.shields.io/badge/Matplotlib-13294B) ![Seaborn](https://img.shields.io/badge/Seaborn-13294B) ![Scikit-learn](https://img.shields.io/badge/Scikit--learn-13294B?logo=scikitlearn&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-13294B?logo=streamlit&logoColor=white) |
| Tools | ![Docker](https://img.shields.io/badge/Docker-13294B?logo=docker&logoColor=white) ![Git](https://img.shields.io/badge/Git-13294B?logo=git&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-13294B?logo=githubactions&logoColor=white) ![Postman](https://img.shields.io/badge/Postman-13294B?logo=postman&logoColor=white) |

## Featured projects

### Support ticket system

A help desk where customers raise tickets, agents answer them and admins assign work and see reports.

**Stack:** FastAPI, PostgreSQL, SQLAlchemy, Redis, Docker, Next.js, TypeScript<br>
**Code:** [backend](https://github.com/SuryaYadav731/fastapi-support-system) and [frontend](https://github.com/SuryaYadav731/support-ticket-frontend)

<details>
<summary>Features, architecture and challenges</summary>

- JWT sign-in with customer, agent and admin roles.
- Tickets with priority, status, assignment, replies, comments and file uploads.
- Admin analytics: tickets per day, status, priority and agent performance.
- Architecture: routers call services, services call repositories, and SQLAlchemy talks to PostgreSQL. Alembic holds the migrations, and GitHub Actions runs the tests and builds the Docker image.
- Challenge: three roles need different rights. The role check is one reusable FastAPI dependency, so routes declare who may call them.

</details>

### Jai Mata Di Temple portal

A website that brings temple information, community updates and donation management into one place.

<a href="https://temple-web-kx3p.onrender.com/"><img src="assets/temple.jpg" width="640" alt="Temple portal home page with a donate button and photo gallery"></a>

**Link:** [live site](https://temple-web-kx3p.onrender.com/) (free hosting, so the first load can take a minute)

### AutoApply

A personal job-search assistant. It collects openings, ranks them against my profile and drafts applications.

**Stack:** Python, JavaScript, Playwright<br>
**Code:** private. It builds on the open-source [ai-job-search](https://github.com/ai-job-search-dev/ai-job-search) project.

### Customer churn prediction

A Streamlit app that estimates how likely a customer is to leave, using a logistic regression model.

**Stack:** Python, scikit-learn, Pandas, Streamlit<br>
**Code:** [churn](https://github.com/SuryaYadav731/churn)

**More:** [call-record dashboard](https://github.com/SuryaYadav731/cogy) with FastAPI, MongoDB location search and React maps, and [Movie-Recommendation](https://github.com/SuryaYadav731/Movie-Recommendation), a content-based recommender notebook I built while learning.

## GitHub activity

<img src="assets/stats.svg" width="100%" alt="GitHub figures: repositories, contributions, followers, stars and main languages">

<img src="assets/contributions.svg" width="100%" alt="Contribution calendar for the last year">

**Recently updated projects**

<!-- activity:start -->
- [churn](https://github.com/SuryaYadav731/churn) · updated 05 Apr 2026
- [cogy](https://github.com/SuryaYadav731/cogy) · updated 25 Mar 2026
- [fastapi-support-system](https://github.com/SuryaYadav731/fastapi-support-system) · updated 20 Mar 2026
- [support-ticket-frontend](https://github.com/SuryaYadav731/support-ticket-frontend) · updated 08 Mar 2026
- [Movie-Recommendation](https://github.com/SuryaYadav731/Movie-Recommendation) · updated 29 Aug 2025
<!-- activity:end -->

<img src="https://komarev.com/ghpvc/?username=suryayadav731&label=Profile%20views&color=1d4ed8&style=flat" alt="">

## Contact

**Roles I'm looking for:** Python Backend Developer, Python Developer, FastAPI Developer, Backend Software Engineer, Software Engineer, Full-Stack Developer, and Junior AI/ML Engineer. I'm open to roles in India and internationally, and I'm available to start immediately.

- Email: [suryayadav222003@gmail.com](mailto:suryayadav222003@gmail.com)
- LinkedIn: [surya-yadav-b51007218](https://www.linkedin.com/in/surya-yadav-b51007218/)
- Portfolio: [suryaportfolio-murex.vercel.app](https://suryaportfolio-murex.vercel.app/)
- GitHub: [SuryaYadav731](https://github.com/SuryaYadav731)
