"""
PATHFINDER AI - Kaggle Notebook Version
=========================================
Kaggle x Google AI Agents Vibe Coding Capstone 2026
Track: Agents for Good

INSTRUCTIONS:
  1. Add your Gemini API key to Kaggle Secrets (key name: GEMINI_API_KEY)
  2. Run all cells in order
  3. Answer the questions about yourself
  4. Get your complete career plan!

SECURITY: Your data is processed in memory only. Never stored.
"""

# ============================================================
# CELL 1: Install dependencies
# ============================================================
# !pip install google-generativeai python-dotenv -q

# ============================================================
# CELL 2: Import and configure
# ============================================================
import os
import asyncio
import google.generativeai as genai
from kaggle_secrets import UserSecretsClient  # Kaggle built-in

# Load API key from Kaggle Secrets (safe - never exposed)
secrets = UserSecretsClient()
GEMINI_API_KEY = secrets.get_secret("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config={"temperature": 0.7, "max_output_tokens": 2048}
)

print("✅ PATHFINDER AI initialized successfully!")

# ============================================================
# CELL 3: Collect student profile
# ============================================================
print("""
╔══════════════════════════════════════════════════════════════╗
║   🧭  PATHFINDER AI  -  Career Clarity for Engineers        ║
║   7 Agents → 1 Complete Career Plan                          ║
║   🔒 Your data is NEVER stored or shared                     ║
╚══════════════════════════════════════════════════════════════╝
""")

# Fill in YOUR details here
profile = {
    "branch":              "CSE",           # Your branch
    "year":                "4",             # Current year
    "cgpa":                "7.5",           # Your CGPA
    "college_tier":        "3",             # 1, 2, or 3
    "known_languages":     "Python, Java",  # What you know
    "known_tools":         "None",          # Frameworks, tools
    "projects_done":       "None",          # Projects so far
    "interest_domains":    "AI, Web Dev",   # What interests you
    "target_role":         "SDE",           # Target job role
    "target_companies":    "Any good company", # Dream companies
    "months_to_placement": "12",            # Months until placement
    "hours_per_day":       "2",             # Study hours available
    "biggest_fear":        "Not getting placed", # Your biggest fear
}

print("✅ Profile loaded. Running 7 agents...")

# ============================================================
# CELL 4: Run all 7 agents
# ============================================================

async def run_agent(prompt: str, agent_name: str) -> str:
    """Run a single agent with error handling."""
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"[{agent_name} error: {str(e)}]"


def build_prompt_agent1(profile):
    return f"""You are an expert career counselor for engineering students in India.
Analyze this student and identify their BEST career domain.
Branch: {profile['branch']}, Year: {profile['year']}, CGPA: {profile['cgpa']}
College Tier: {profile['college_tier']}
Skills: {profile['known_languages']} | {profile['known_tools']}
Projects: {profile['projects_done']}
Interests: {profile['interest_domains']}
Months to placement: {profile['months_to_placement']}

Give TOP 3 domain recommendations with honest reasoning.
Format clearly with sections for each domain."""


def build_prompt_agent2(profile, agent1_result):
    return f"""You are a brutally honest placement officer.
Give this student their REAL job readiness score out of 100.
Branch: {profile['branch']}, CGPA: {profile['cgpa']}, Tier: {profile['college_tier']}
Skills: {profile['known_languages']}, Projects: {profile['projects_done']}
Target: {profile['target_companies']}
Domain recommended: {agent1_result[:300]}

Give score breakdown, strengths, weaknesses, realistic company targets."""


def build_prompt_agent3(profile, agent1_result, agent2_result):
    return f"""You are a senior technical interviewer.
Identify EXACT skill gaps for this student's target domain.
Current skills: {profile['known_languages']} | {profile['known_tools']}
Hours/day: {profile['hours_per_day']}, Months: {profile['months_to_placement']}
Domain: {agent1_result[:200]}
Reality score: {agent2_result[:200]}

List specific skills to learn, prioritized by impact. Name exact technologies."""


def build_prompt_agent4(profile, skill_gaps):
    return f"""You are a learning coach for tier-3 engineering students.
Create a REALISTIC week-by-week learning plan using ONLY free resources.
Hours/day: {profile['hours_per_day']}, Months: {profile['months_to_placement']}
Branch: {profile['branch']}, College tier: {profile['college_tier']}
Skill gaps to fill: {skill_gaps[:400]}

Give specific weekly tasks with free resource names (YouTube channels, websites)."""


def build_prompt_agent5(profile, agent1_result, skill_gaps):
    return f"""You are a senior engineer who reviews portfolios.
Design 3 portfolio projects for this tier-3 student.
Skills: {profile['known_languages']} | {profile['known_tools']}
Domain: {agent1_result[:200]}
Skills being learned: {skill_gaps[:300]}
Months available: {profile['months_to_placement']}

Project 1 = beginner, Project 3 = impressive showstopper.
Give exact tech stack, features, and interview pitch for each."""


def build_prompt_agent6(profile, agent1_result, portfolio):
    return f"""You are an expert resume writer for tier-3 engineering students.
Build a complete ATS-friendly resume. Use ONLY real information.
Branch: {profile['branch']}, Grad: 2027, CGPA: {profile['cgpa']}
Skills: {profile['known_languages']} | {profile['known_tools']}
Existing projects: {profile['projects_done']}
Domain: {agent1_result[:150]}
Portfolio projects to include: {portfolio[:300]}

Use [YOUR NAME], [your.email@gmail.com], [+91-XXXXXXXXXX] as placeholders for personal info."""


def build_prompt_agent7(profile, agent1_result, agent2_result):
    return f"""You are a career strategist who helps students succeed even when Plan A fails.
Design a realistic Plan B for this student.
Domain attempted: {agent1_result[:200]}
Reality score: {agent2_result[:200]}
Branch: {profile['branch']}, Tier: {profile['college_tier']}
Biggest fear: {profile['biggest_fear']}
Months available: {profile['months_to_placement']}

Give 3 Plan B options with trigger conditions, salary ranges, and action steps.
Be honest but encouraging."""


async def run_all_agents(profile):
    """Run all 7 agents in sequence. Each builds on previous results."""

    results = {}

    print("🔍 Agent 1: Discovering your best domain...")
    results["discovery"] = await run_agent(build_prompt_agent1(profile), "DiscoveryAgent")

    print("📊 Agent 2: Running reality check...")
    results["reality_check"] = await run_agent(
        build_prompt_agent2(profile, results["discovery"]), "RealityCheckAgent"
    )

    print("🎯 Agent 3: Analyzing skill gaps...")
    results["skill_gap"] = await run_agent(
        build_prompt_agent3(profile, results["discovery"], results["reality_check"]),
        "SkillGapAgent"
    )

    print("📅 Agent 4: Building learning roadmap...")
    results["learning_path"] = await run_agent(
        build_prompt_agent4(profile, results["skill_gap"]), "LearningPathAgent"
    )

    print("💼 Agent 5: Designing portfolio projects...")
    results["portfolio"] = await run_agent(
        build_prompt_agent5(profile, results["discovery"], results["skill_gap"]),
        "PortfolioBuilderAgent"
    )

    print("📄 Agent 6: Building your resume...")
    results["resume"] = await run_agent(
        build_prompt_agent6(profile, results["discovery"], results["portfolio"]),
        "ResumeAgent"
    )

    print("🔄 Agent 7: Preparing Plan B...")
    results["plan_b"] = await run_agent(
        build_prompt_agent7(profile, results["discovery"], results["reality_check"]),
        "PlanBAgent"
    )

    print("\n✅ All 7 agents complete!\n")
    return results


# Run all agents
results = asyncio.run(run_all_agents(profile))

# ============================================================
# CELL 5: Display complete report
# ============================================================

sections = {
    "discovery":     "🔍 AGENT 1: DOMAIN DISCOVERY",
    "reality_check": "📊 AGENT 2: REALITY CHECK",
    "skill_gap":     "🎯 AGENT 3: SKILL GAP ANALYSIS",
    "learning_path": "📅 AGENT 4: LEARNING ROADMAP",
    "portfolio":     "💼 AGENT 5: PORTFOLIO PROJECTS",
    "resume":        "📄 AGENT 6: YOUR RESUME",
    "plan_b":        "🔄 AGENT 7: PLAN B STRATEGY",
}

print("\n" + "═"*65)
print("  🧭  PATHFINDER AI - YOUR COMPLETE CAREER PLAN")
print("═"*65)

for key, title in sections.items():
    print(f"\n{'─'*65}")
    print(f"  {title}")
    print(f"{'─'*65}\n")
    print(results[key])

print("\n" + "═"*65)
print("  ✅  PATHFINDER REPORT COMPLETE")
print("═"*65)
print("""
📌 SAVE THIS OUTPUT before closing the notebook!
🔒 No personal data was stored during this session.
""")
