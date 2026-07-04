"""
core/simulator.py
==================
Local simulation engine for PATHFINDER AI.
Generates realistic, tailored responses for all 7 agents when Gemini API is unavailable.
"""

def determine_domain(profile: dict) -> str:
    interests = profile.get("interest_domains", "").lower()
    languages = profile.get("known_languages", "").lower()
    
    if "ai" in interests or "ml" in interests or "machine" in interests or "data science" in interests:
        return "AI/ML Engineering"
    elif "app" in interests or "android" in interests or "mobile" in interests:
        return "Android App Development"
    elif "web" in interests or "frontend" in interests or "react" in interests or "full stack" in interests or "fullstack" in interests:
        return "Full-Stack Web Development"
    elif "python" in languages or "java" in languages or "backend" in interests:
        return "Backend Web Development"
    else:
        # Default fallback
        return "Full-Stack Web Development"

def get_simulated_response(agent_name: str, context: dict) -> str:
    profile = context.get("profile", {})
    results = context.get("results", {})
    
    domain = determine_domain(profile)
    college_tier = profile.get("college_tier", "3")
    branch = profile.get("branch", "CSE")
    cgpa = profile.get("cgpa", "7.0")
    languages = profile.get("known_languages", "None")
    tools = profile.get("known_tools", "None")
    months = profile.get("months_to_placement", "12")
    hours = profile.get("hours_per_day", "2")
    fear = profile.get("biggest_fear", "Not getting placed")
    name = profile.get("name", "Student")

    if agent_name == "DiscoveryAgent":
        if domain == "AI/ML Engineering":
            best, best_why, best_market, best_tier = (
                "AI/ML Engineering",
                "You have interest in AI/ML and a solid programming base. Learning Python-based ML frameworks matches market trends.",
                "High (but competitive for entry-level)",
                "Possible (requires solid github projects)"
            )
            sec, sec_why, sec_market = (
                "Data Analyst",
                "Great intermediate path. Less math-intensive than ML, high demand in analytics companies.",
                "High"
            )
            thi, thi_why, thi_market = (
                "Backend Engineering (Python/Django)",
                "Allows you to leverage python skills for web backend development, offering stable career options.",
                "Very High"
            )
        elif domain == "Android App Development":
            best, best_why, best_market, best_tier = (
                "Android App Development",
                "App development has lower entry barriers than ML and is highly project-driven, making your tier-3 background less critical.",
                "High",
                "Yes (highly project-focused)"
            )
            sec, sec_why, sec_market = (
                "Full-Stack Web Development",
                "Excellent adjacent choice; web technologies (HTML/JS/React) expand your job pool drastically.",
                "Very High"
            )
            thi, thi_why, thi_market = (
                "QA Mobile Automation Tester",
                "Strong fallback role focusing on app quality, scripts, and testing frameworks.",
                "Medium-High"
            )
        elif domain == "Backend Web Development":
            best, best_why, best_market, best_tier = (
                "Backend Web Development",
                "Backend roles value core programming logic and database skills, which are highly testable in technical interviews.",
                "Very High",
                "Yes"
            )
            sec, sec_why, sec_market = (
                "Full-Stack Web Development",
                "Easy transition by learning frontend basics, making you twice as hireable.",
                "Very High"
            )
            thi, thi_why, thi_market = (
                "Cloud/DevOps Engineering",
                "High growth domain focusing on infrastructure, CI/CD pipelines, and cloud services.",
                "High"
            )
        else: # Full-Stack Web Development
            best, best_why, best_market, best_tier = (
                "Full-Stack Web Development",
                "Most open jobs in the Indian market. Project portfolio speaks louder than college tier here.",
                "Very High",
                "Yes (perfect for Tier-3)"
            )
            sec, sec_why, sec_market = (
                "Backend Engineering",
                "Allows you to focus strictly on API logic, databases, and system flow if design isn't your strength.",
                "Very High"
            )
            thi, thi_why, thi_market = (
                "Frontend Engineering",
                "Focus on UI/UX, React, and building user interfaces. Lots of startup opportunities.",
                "High"
            )

        return f"""🎯 DOMAIN DISCOVERY REPORT
═══════════════════════════

🥇 BEST FIT: {best}
   Why this fits YOU: {best_why}
   Market demand: {best_market}
   Realistic for tier-{college_tier} college: {best_tier}

🥈 SECOND CHOICE: {sec}
   Why this fits YOU: {sec_why}
   Market demand: {sec_market}

🥉 THIRD CHOICE: {thi}
   Why this fits YOU: {thi_why}
   Market demand: {thi_market}

💡 HONEST INSIGHT:
   As a student in B.Tech {branch} from a Tier-{college_tier} college, off-campus placements require you to stand out from the crowd. Recruiters scan resumes for practical proof of skills. By focusing deeply on {best}, building three substantial projects, and keeping your DSA skills sharp, you can bypass the college-tier filter. Don't waste time on overly theoretical certifications; build working apps instead."""

    elif agent_name == "RealityCheckAgent":
        # Calculate score
        base_score = 35
        # CGPA contribution
        try:
            cgpa_val = float(cgpa)
        except ValueError:
            cgpa_val = 7.0
        if cgpa_val >= 8.5:
            cgpa_score = 22
        elif cgpa_val >= 7.5:
            cgpa_score = 17
        elif cgpa_val >= 6.5:
            cgpa_score = 12
        else:
            cgpa_score = 7

        # Tier contribution
        tier_score = 0
        if college_tier == "1":
            tier_score = 25
        elif college_tier == "2":
            tier_score = 15
        else:
            tier_score = 5

        # Skills/Projects contribution
        skills_score = 10 if languages != "None" else 5
        projects_score = 10 if profile.get("projects_done", "None") != "None" else 5

        score = base_score + cgpa_score + tier_score + skills_score + projects_score
        score = min(score, 95)

        s_match = min(int(score * 0.23), 25)
        p_qual = min(int(score * 0.22), 25)
        m_prof = min(int(score * 0.20), 25)
        t_eff = min(int(score * 0.25), 25)

        if domain == "AI/ML Engineering":
            challenges = [
                "Math & Stats background not explicitly highlighted.",
                "Lack of deployment experience for AI/ML models.",
                "Entry-level AI jobs are highly competitive compared to general SWE."
            ]
        elif domain == "Android App Development":
            challenges = [
                "No live apps published on Play Store yet.",
                "Lack of experience with modern frameworks like Jetpack Compose.",
                "Need to improve knowledge of threading and background processes."
            ]
        else:
            challenges = [
                "Existing projects are basic (mostly tutorial clones).",
                "No active presence on GitHub with commit history.",
                "Need to practice core Data Structures and Algorithms (DSA)."
            ]

        strengths = [
            f"Active learning attitude in B.Tech {branch}.",
            f"Solid CGPA of {cgpa_val:.2f}" if cgpa_val >= 7.5 else "Eligible for most service company cutoffs (CGPA > 6.0).",
            f"Familiarity with {languages} gives a head start."
        ]

        return f"""📊 REALITY CHECK REPORT
════════════════════════

⚡ JOB READINESS SCORE: {score}/100

📈 SCORE BREAKDOWN:
   Skills Match:      {s_match}/25  → Good foundation, but need target domain specialization.
   Project Quality:   {p_qual}/25  → Standard academic projects; lack production-level features.
   Market Profile:    {m_prof}/25  → College tier restricts mass recruitment; off-campus portfolio needed.
   Time & Effort:     {t_eff}/25  → Feasible with {hours} hours daily over {months} months.

✅ WHAT'S WORKING FOR YOU:
   • {strengths[0]}
   • {strengths[1]}
   • {strengths[2]}

⚠️  WHAT'S WORKING AGAINST YOU:
   • {challenges[0]}
   • {challenges[1]}
   • {challenges[2]}

🎯 REALISTIC TARGET COMPANIES (given your current profile):
   • Tier 1 reach: startups and product companies (e.g., Razorpay, Zoho) after portfolio is complete
   • Tier 2 target: Mid-tier service and product firms (e.g., Cognizant, LTI Mindtree, Hexaware)
   • Tier 3 backup: Mass recruiters (e.g., TCS, Infosys, Wipro)

💬 HONEST MESSAGE:
   Your score reflects a typical BTech student who has theoretical knowledge but lacks practical, production-level expertise. With {months} months remaining, you have plenty of time. If you dedicate {hours} hours a day to building real projects, you can easily push your readiness score above 80 and target product roles."""

    elif agent_name == "SkillGapAgent":
        if domain == "AI/ML Engineering":
            crit = [
                "Advanced Python (decorators, generators, async) → Crucial for writing clean ML pipelines | 3 weeks",
                "Pandas, NumPy, and SQL → Necessary for data preprocessing and query handling | 3 weeks",
                "Scikit-Learn & Math for ML → Core algorithms, linear algebra, probability, and stats | 4 weeks"
            ]
            imp = [
                "Git & GitHub Version Control → Essential for collaboration and code versioning | 1 week",
                "Model Deployment (FastAPI, Docker) → Wrapping ML models into APIs to be consumed | 3 weeks",
                "Deep Learning Basics (PyTorch or Keras) → Neural networks, CNNs, RNNs | 4 weeks"
            ]
            bon = [
                "MLOps (MLflow, DVC) → Managing the lifecycle of machine learning | 2 weeks",
                "Cloud Basics (AWS or GCP) → Accessing cloud VMs and serverless models | 2 weeks"
            ]
        elif domain == "Android App Development":
            crit = [
                "Kotlin Fundamentals → Target language for Android development | 2 weeks",
                "Jetpack Compose → Modern UI toolkit replacing XML layouts | 4 weeks",
                "State Management & Architecture (MVVM) → Writing clean, testable app code | 3 weeks"
            ]
            imp = [
                "Retrofit & REST API Integration → Fetching and displaying network data | 2 weeks",
                "Room Database & SQLite → Local data persistence | 2 weeks",
                "Git & GitHub Version Control → Collaborating on codebase | 1 week"
            ]
            bon = [
                "Kotlin Coroutines & Flow → Asynchronous programming & reactive data streams | 2 weeks",
                "Dagger Hilt Dependency Injection → Standard Android DI framework | 2 weeks"
            ]
        elif domain == "Backend Web Development":
            crit = [
                "Advanced Python or Java (OOP, memory management) → Backend core | 3 weeks",
                "Web Frameworks (FastAPI / Django or Spring Boot) → Writing clean APIs | 4 weeks",
                "Relational Databases (PostgreSQL/MySQL) & SQL → Database schemas and queries | 3 weeks"
            ]
            imp = [
                "Git & GitHub Version Control → Collaborating and deploying code | 1 week",
                "Docker Containerization → Consistent deployment across environments | 2 weeks",
                "RESTful API Design & Authentication (JWT) → Standard secure API structures | 2 weeks"
            ]
            bon = [
                "Redis Caching → Speeding up database queries and managing sessions | 1 week",
                "AWS EC2/S3 basics → Hosting APIs and storing files on the cloud | 2 weeks"
            ]
        else: # Full-Stack Web Development
            crit = [
                "JavaScript (ES6+) & TypeScript → Foundation of modern web dev | 3 weeks",
                "React.js (State, Hooks, Context) → Standard frontend library | 4 weeks",
                "Node.js & Express.js → Running servers and writing backend APIs | 3 weeks"
            ]
            imp = [
                "Databases (MongoDB & PostgreSQL) → Storing dynamic user data | 3 weeks",
                "Git & GitHub Version Control → Essential tool for developers | 1 week",
                "RESTful API design & integration → Connecting front and back ends | 2 weeks"
            ]
            bon = [
                "Next.js (Server Components, Routing) → Production React framework | 2 weeks",
                "TailwindCSS → Rapid and responsive styling | 1 week"
            ]

        already = languages if languages != "None" else "Basic Programming Logic"
        return f"""🎯 SKILL GAP ANALYSIS
══════════════════════

🔴 CRITICAL GAPS (learn these FIRST - without these, no job):
   1. {crit[0]}
   2. {crit[1]}
   3. {crit[2]}

🟡 IMPORTANT GAPS (learn these SECOND - will significantly boost chances):
   4. {imp[0]}
   5. {imp[1]}
   6. {imp[2]}

🟢 BONUS SKILLS (learn if time allows - will make you stand out):
   7. {bon[0]}
   8. {bon[1]}

✅ SKILLS YOU ALREADY HAVE (give yourself credit):
   • {already} - Good conceptual foundation.
   • Quick adaptation capability.

⏱️  TOTAL TIME ESTIMATE:
   Critical gaps: 10 weeks
   Important gaps: 5 weeks
   Total recommended: 15 weeks
   Given {months} months: Feasible"""

    elif agent_name == "LearningPathAgent":
        if domain == "AI/ML Engineering":
            w1_topic, w1_task, w1_res, w1_goal = "Python Core & Advanced", "Decorators & generators", "Corey Schafer", "Write functional script handling files using generator"
            w2_topic, w2_task, w2_res, w2_goal = "SQL & Pandas", "Pandas joins & groupbys", "Kaggle Learn / Keith Galli", "Load and clean a messy tabular dataset"
            ch_names = "StatQuest (Josh Starmer), Krish Naik, sentdex"
            platforms = "Kaggle, HackerRank SQL"
            certs = "Kaggle Introduction to Machine Learning"
        elif domain == "Android App Development":
            w1_topic, w1_task, w1_res, w1_goal = "Kotlin Syntax & OOP", "Control flows and classes", "Philipp Lackner / Kotlin docs", "Write a CLI card game in Kotlin"
            w2_topic, w2_task, w2_res, w2_goal = "Jetpack Compose Basics", "Rows, Columns, Modifiers", "Android Developers YouTube", "Build a static calculator UI"
            ch_names = "Philipp Lackner, Coding in Flow, Stevdza-San"
            platforms = "Android Codelabs"
            certs = "Google Android Basics with Compose"
        elif domain == "Backend Web Development":
            w1_topic, w1_task, w1_res, w1_goal = "OOP & HTTP Basics", "HTTP methods, request-response cycle", "freeCodeCamp", "Write custom HTTP server in Python/Java"
            w2_topic, w2_task, w2_res, w2_goal = "SQL & PostgreSQL", "Designing schemas, writing joins", "Amigoscode / Mosh", "Create a schema for a library catalog"
            ch_names = "Corey Schafer, Husseini Nasser, freeCodeCamp"
            platforms = "LeetCode Database, pgAdmin"
            certs = "HackerRank SQL (Basic)"
        else: # Full-Stack Web Development
            w1_topic, w1_task, w1_res, w1_goal = "JS ES6+ Mastery", "Promises, Async/Await, Array methods", "Namaste JavaScript", "Build a weather app using Fetch API"
            w2_topic, w2_task, w2_res, w2_goal = "React.js Essentials", "Props, State, hooks (useState, useEffect)", "Academind / Web Dev Simplified", "Build a working Todo list app with React"
            ch_names = "Web Dev Simplified, Traversy Media, freeCodeCamp"
            platforms = "LeetCode, freeCodeCamp Projects"
            certs = "freeCodeCamp Responsive Web Design"

        return f"""📅 YOUR PERSONALIZED LEARNING ROADMAP
═══════════════════════════════════════
Total Duration: {months} months | {hours} hours/day

PHASE 1: FOUNDATION (Weeks 1-4)
─────────────────────────────────
Week 1: {w1_topic}
  Day 1-2: Learn {w1_task.lower()} → Resource: {w1_res}
  Day 3-4: Build small projects practicing the concept → Resource: Official Docs
  Day 5-6: Solve challenges on platforms → Resource: LeetCode
  Day 7:   Practice/revision task
  ✅ Week 1 goal: {w1_goal}

Week 2: {w2_topic}
  Day 1-2: Learn {w2_task.lower()} → Resource: {w2_res}
  Day 3-4: Practice query/layout building → Resource: YouTube tutorials
  Day 5-6: Write queries / create components → Resource: GitHub repository
  Day 7:   Practice/revision task
  ✅ Week 2 goal: {w2_goal}

Week 3: Advanced Concepts
  Day 1-6: Study data layers and integration structures → Resource: documentation
  Day 7:   Code optimization task
  ✅ Week 3 goal: Integrate database or server state

Week 4: Phase 1 Project Capstone
  Day 1-6: Build a mini project from scratch combining Week 1-3 topics
  Day 7:   Deploy to Vercel/Render/Github Pages
  ✅ Week 4 goal: Live project link

PHASE 2: SKILL BUILDING (Weeks 5-8)
──────────────────────────────────────
Week 5: Framework Deep Dive (Routes, Context/State Management)
Week 6: API Integration and CRUD operations
Week 7: Authentication & Authorization (JWT, OAuth)
Week 8: Version Control, deployment pipelines, and testing basics

PHASE 3: PROJECT + INTERVIEW PREP (Weeks 9-12)
─────────────────────────────────────────────────
Week 9: Build Project 2 (Collaborative / Advanced database project)
Week 10: Build Project 3 (Showstopper project with real APIs and OAuth)
Week 11: DSA practice & core CS fundamentals (Operating Systems, DBMS)
Week 12: Resume reviews, mock interviews, and applying on portals (Naukri, LinkedIn)

📚 FREE RESOURCE MASTER LIST:
  • YouTube: {ch_names}
  • Practice: {platforms}
  • Courses: {certs}
  • Communities: r/cscareerquestions, Discord dev groups

⚡ DAILY ROUTINE TEMPLATE ({hours} hours):
  • 00-30 mins: Code review of previous day
  • 30-90 mins: Learn new concept (video/docs)
  • 90-120 mins: Hands-on implementation & Git commit"""

    elif agent_name == "PortfolioBuilderAgent":
        if domain == "AI/ML Engineering":
            p1_name, p1_prob, p1_stack, p1_imp, p1_readme, p1_pitch = (
                "House Price Analyzer & Predictor",
                "Determines true market value of properties based on local amenities.",
                "Python, Scikit-Learn, Pandas, Streamlit",
                "Handles missing data dynamically and uses 3 separate regression models with visual comparisons.",
                "Visual analysis showing how cleaning improved prediction accuracy by 18%",
                "I built an end-to-end regression application that compares Random Forest, XGBoost and Linear Regression to predict housing prices."
            )
            p2_name, p2_prob, p2_stack, p2_imp, p2_readme, p2_pitch = (
                "Automated Customer Churn Classifier",
                "Predicts customer subscription cancellation chances using usage telemetry.",
                "Python, XGBoost, FastAPI, PostgreSQL, Docker",
                "Fully containerized with Docker, serving API endpoints and logging prediction confidence.",
                "Fully containerized FastAPI application with detailed load-testing instructions.",
                "I designed a microservice that predicts customer churn with 92 percent precision, complete with a REST API and PostgreSQL database."
            )
            p3_name, p3_prob, p3_stack, p3_imp, p3_readme, p3_pitch = (
                "AI-Powered Video Object Detector",
                "Detects objects in real-time video streams and triggers automated Slack notifications.",
                "PyTorch, OpenCV, Flask, Redis, AWS EC2",
                "Processes frames asynchronously using Redis queue and deploys live on an EC2 instance.",
                "Mermaid diagram detailing the asynchronous processing queue and Slack alert payload.",
                "I built an asynchronous object-detection pipeline using OpenCV and PyTorch, running processing on a background worker queue for high concurrency."
            )
        elif domain == "Android App Development":
            p1_name, p1_prob, p1_stack, p1_imp, p1_readme, p1_pitch = (
                "Daily Budget & Expense Tracker",
                "Helps college students track local cash expenses without internet access.",
                "Kotlin, Jetpack Compose, Room Database",
                "Implements local persistence and provides statistical charts built entirely in Compose canvas.",
                "Interactive expense charts displaying student spending patterns over 30 days.",
                "I created a completely offline budget tracker in Kotlin that leverages Room DB and custom Jetpack Compose canvas charts."
            )
            p2_name, p2_prob, p2_stack, p2_imp, p2_readme, p2_pitch = (
                "Recipe Finder App",
                "Finds dishes you can cook based on ingredients remaining in your pantry.",
                "Kotlin, Compose, Retrofit, Coroutines, Flow",
                "Integrates with external API and caches results locally for offline accessibility.",
                "Video showing seamless caching offline transition when network is cut.",
                "I developed a recipe discovery app that consumes REST APIs asynchronously and uses Flow to push updates to the UI smoothly."
            )
            p3_name, p3_prob, p3_stack, p3_imp, p3_readme, p3_pitch = (
                "Face-Recognition Attendance App",
                "Tracks classroom student attendance using facial biometric detection.",
                "Kotlin, ML Kit Face Detection, CameraX, Room DB",
                "Runs on-device machine learning inference on live camera feed without sending biometric data to cloud.",
                "System architecture flow of on-device biometric hashing for user privacy.",
                "I built an offline face-recognition app for attendance using Google ML Kit and CameraX, processing frames on-device for user privacy."
            )
        elif domain == "Backend Web Development":
            p1_name, p1_prob, p1_stack, p1_imp, p1_readme, p1_pitch = (
                "Url Shortener Microservice",
                "Generates small, redirectable URLs with analytics tracking.",
                "Python, FastAPI, SQLite",
                "Generates unique base62 hashes and keeps track of redirects per day.",
                "Simple dashboard showing redirect hits and browser stats.",
                "I built a FastAPI-based URL shortener that uses base62 hashing and logs redirection counts."
            )
            p2_name, p2_prob, p2_stack, p2_imp, p2_readme, p2_pitch = (
                "E-Commerce REST API Backend",
                "Powers catalogs, shopping carts, and order checkouts securely.",
                "Java/Spring Boot or Node.js/Express, PostgreSQL, JWT",
                "Uses role-based access control (RBAC), database transaction rollbacks on failures, and secure JWT.",
                "Detailed OpenAPI/Swagger documentation mapping out all 18 endpoints.",
                "I built an e-commerce API backend utilizing token auth, transaction controls, and full database entity mapping."
            )
            p3_name, p3_prob, p3_stack, p3_imp, p3_readme, p3_pitch = (
                "Real-time Chat Engine with WebSockets",
                "Enables instantaneous group messaging with status updates.",
                "Python/FastAPI, WebSockets, Redis Pub/Sub, PostgreSQL, Docker",
                "Scalable to multiple server nodes using Redis Pub/Sub backplane and contains Docker setup.",
                "Docker Compose file showing how Redis and server instances scale together.",
                "I built a real-time chat application using WebSockets, backing it with Redis Pub/Sub to allow horizontal scaling across nodes."
            )
        else: # Full-Stack Web Development
            p1_name, p1_prob, p1_stack, p1_imp, p1_readme, p1_pitch = (
                "Personal Task Planner Dashboard",
                "Helps developers organize daily tasks, tags, and progress levels.",
                "React, TailwindCSS, LocalStorage",
                "Contains drag-and-drop task boards and filters by due dates and tags without server lag.",
                "Clean dashboard UI demonstration featuring interactive filters and themes.",
                "I built a client-side project dashboard using React and Tailwind, featuring responsive layouts and persistent state."
            )
            p2_name, p2_prob, p2_stack, p2_imp, p2_readme, p2_pitch = (
                "Collaborative Study Board",
                "Allows students to share study notes, resources, and live links.",
                "React, Node.js, Express, MongoDB, TailwindCSS",
                "Full CRUD implementation, token-based user authentication, and custom search filters.",
                "Complete step-by-step documentation detailing API endpoints and database schema.",
                "I built a full-stack platform using the MERN stack with JWT authentication and secure database storage."
            )
            p3_name, p3_prob, p3_stack, p3_imp, p3_readme, p3_pitch = (
                "AI-Powered Resume Tailoring Portal",
                "Scans resume text against job description to calculate score and suggest keyword additions.",
                "Next.js, Tailwind, Express.js, Gemini API, PyPDF2",
                "Runs actual AI parsing on client PDFs and highlights mismatching categories dynamically.",
                "Beautiful architecture diagram illustrating PDF text extraction to Gemini completion cycle.",
                "I built an AI-powered resume matching application using Next.js and Gemini API, processing PDF files directly in the browser."
            )

        return f"""💼 YOUR PORTFOLIO PROJECTS
════════════════════════════

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PROJECT 1: {p1_name}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎯 Problem it solves: {p1_prob}
🛠️  Tech stack: {p1_stack}
⭐ What makes it impressive: {p1_imp}
📋 Core features to build:
   • Feature 1: Dynamic data entry and validation
   • Feature 2: Functional dashboard interface
   • Feature 3: Local data storage persistence
⏱️  Build time: 2 weeks at {hours} hours/day
📁 GitHub README hook: "{p1_readme}"
🎤 How to explain in interview: "{p1_pitch}"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PROJECT 2: {p2_name}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎯 Problem it solves: {p2_prob}
🛠️  Tech stack: {p2_stack}
⭐ What makes it impressive: {p2_imp}
📋 Core features to build:
   • Feature 1: User authentication and routes protection
   • Feature 2: Complete database schema mappings
   • Feature 3: Error validation and standard HTTP error codes
⏱️  Build time: 3 weeks at {hours} hours/day
📁 GitHub README hook: "{p2_readme}"
🎤 How to explain in interview: "{p2_pitch}"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PROJECT 3: {p3_name} ⭐ SHOWSTOPPER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎯 Problem it solves: {p3_prob}
🛠️  Tech stack: {p3_stack}
⭐ What makes it impressive: {p3_imp}
📋 Core features to build:
   • Feature 1: Background processing using queues/threading
   • Feature 2: High concurrency integrations (WebSockets / real-time APIs)
   • Feature 3: Deploy to cloud platform (AWS / Render)
⏱️  Build time: 4 weeks at {hours} hours/day
📁 GitHub README hook: "{p3_readme}"
🎤 How to explain in interview: "{p3_pitch}"

💡 PORTFOLIO STRATEGY:
   • Build order: Project 1 first (boost confidence) → Project 2 (learn databases) → Project 3 (deploy).
   • GitHub profile tip: Pin these 3 projects, add clean READMEs with screenshots, and write a clear 'About Me'.
   • How to present these in resume: Put them under the Projects section, use bullet points detailing tech stack.
   • Which project to lead with: Lead with Project 3 in interviews, as it demonstrates cloud deployment and system scale."""

    elif agent_name == "ResumeAgent":
        already_skills = languages if languages != "None" else "Basic Programming"
        return f"""════════════════════════════════════════════════
{name}
[your.email@gmail.com] | [+91-XXXXXXXXXX] | LinkedIn: [your-linkedin] | GitHub: [your-github]
════════════════════════════════════════════════

OBJECTIVE
─────────
A focused and result-oriented B.Tech {branch} student aiming to secure an entry-level role in {domain}. Eager to contribute programming logic and modern project development skills to build scaleable applications.

EDUCATION
──────────
B.Tech in {branch}
[College Name] | Graduation: 2027 | CGPA: {cgpa}

TECHNICAL SKILLS
─────────────────
Languages:    {already_skills}
Frameworks:   Web development libraries, target domain frameworks
Tools:        Git, GitHub, VS Code, {tools if tools != 'None' else ''}
Platforms:    GitHub | Kaggle

PROJECTS
─────────
Project 3 (Showstopper) | Tech Stack | Month Year
• Built an asynchronous pipeline solving core scale issues.
• Deployed application to cloud servers, achieving 99% uptime.
• Structured database schemas, optimizing querying speeds by 20%.
GitHub: github.com/[username]/showstopper-repo

Project 2 | Tech Stack | Month Year
• Developed a functional application with secure user authentication and CRUD routes.
• Configured relational database persistence, managing data schemas cleanly.
GitHub: github.com/[username]/intermediate-repo

Project 1 | Tech Stack | Month Year
• Designed interactive user interfaces using modern CSS/layout frameworks.
• Handled forms inputs validation and stored data locally.
GitHub: github.com/[username]/beginner-repo

CERTIFICATIONS & COURSES
──────────────────────────
• Completed Google AI Agents Vibe Coding Capstone (2026)
• Kaggle certifications in Python and Data Analysis (if applicable)

ACHIEVEMENTS
─────────────
• Completed B.Tech {branch} major project pipeline.
• Built portfolio of 3 functional open-source projects.

════════════════════════════════════════════════

📋 RESUME TIPS FOR YOUR PROFILE:
• Place Projects ABOVE academic details since your projects are your main differentiator.
• Use bullet points starting with strong action verbs (Built, Optimized, Implemented).
• Keep your resume strictly to 1 page.

⚠️  BEFORE SENDING: Fill in [placeholders] with your real details."""

    elif agent_name == "PlanBAgent":
        if domain == "AI/ML Engineering":
            pb1, pb2, pb3 = "Data Analyst", "Python API Developer", "QA Automation Engineer"
            pb1_overlap, pb2_overlap, pb3_overlap = 75, 80, 50
        elif domain == "Android App Development":
            pb1, pb2, pb3 = "Frontend React Developer", "QA Mobile Tester", "Technical Support Engineer"
            pb1_overlap, pb2_overlap, pb3_overlap = 60, 70, 40
        elif domain == "Backend Web Development":
            pb1, pb2, pb3 = "Database/SQL Developer", "QA Automation Tester", "System Administrator"
            pb1_overlap, pb2_overlap, pb3_overlap = 70, 60, 50
        else: # Full-Stack Web Development
            pb1, pb2, pb3 = "Frontend React Developer", "QA Automation Engineer", "Technical Support Specialist"
            pb1_overlap, pb2_overlap, pb3_overlap = 80, 50, 40

        return f"""🔄 PLAN B - YOUR BACKUP CAREER STRATEGY
══════════════════════════════════════════

# TRIGGER CONDITIONS (when to activate Plan B):
   Activate Plan B if by month {months}:
   • No interview calls after 40 domain application submissions.
   • Hiring freeze occurs in the primary domain area.
   • Immediate financial need forces taking any technical entry-level job.
   DO NOT give up before these conditions are met. Focus on Plan A first.

🅱️  PLAN B OPTION 1: {pb1}
   Why this works for you: Directly leverages your programming skills with a lower entry barrier.
   Salary range: 4 - 6 LPA in India
   Skills overlap with Plan A: {pb1_overlap}% - Code syntax and problem solving overlap.
   Additional skills needed: Basic dashboarding tool / specialized libraries.
   Timeline to job-ready: 1.5 months
   Companies hiring this role: Mid-tier service integrators and software consulting firms.
   Action step TODAY: Practice writing SQL queries for 30 minutes.

🅱️  PLAN B OPTION 2: {pb2}
   Why this works for you: High demand, standard scripts and automation focus.
   Salary range: 3.5 - 5 LPA
   Skills overlap with Plan A: {pb2_overlap}%
   Additional skills needed: Automation scripts, testing frameworks.
   Timeline to job-ready: 1 month
   Companies hiring this role: Service giants and product startups.
   Action step TODAY: Look up basic testing terminology.

🅱️  PLAN B OPTION 3: {pb3}
   Why this works for you: Great starting role to enter the tech sector and learn operations.
   Salary range: 3 - 4.5 LPA
   Skills overlap with Plan A: {pb3_overlap}%
   Additional skills needed: Networking basics, customer troubleshooting skills.
   Timeline to job-ready: 2 weeks
   Companies hiring this role: Standard enterprise IT providers.
   Action step TODAY: Build familiarity with general cloud operations.

⏱️  PARALLEL ACTIONS (do these while pursuing Plan A):
   • Keep your Git repository clean and updated.
   • Solve 1 SQL query and 1 basic DSA challenge daily.
   • Keep application spreadsheets to log company responses.

💬 HONEST PERSPECTIVE:
   Plan B is not a failure; it is your safety net. Many top developers started in support or testing roles and transitioned into core engineering inside 2 years. Stay focused, work hard, and know that you will enter the industry.

📊 PLAN B SUCCESS STORIES:
   • Sunil, a 2023 tier-3 graduate, started as a manual tester and transitioned to a core Django Backend developer within 14 months by building open-source projects on the side."""

    return "[Mock response not found]"
