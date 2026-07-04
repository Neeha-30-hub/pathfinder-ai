"""
agents/agent5_portfolio.py
===========================
PortfolioBuilderAgent - Designs 3 portfolio projects to build.

INPUT:  Profile + Domain + Skill Gaps + Learning Plan
OUTPUT: 3 specific portfolio projects with full specs

WHY THIS MATTERS:
  For tier-3 students, projects ARE the resume.
  Projects must be:
  - Unique enough to stand out
  - Simple enough to actually complete
  - Impressive enough to get interviews
  - Built with skills the student is learning
"""

from core.base_agent import BaseAgent


class PortfolioBuilderAgent(BaseAgent):
    """
    Agent 5: Designs 3 portfolio projects tailored to student's domain and skills.
    Projects are realistic, impressive, and completable.
    """

    agent_name = "PortfolioBuilderAgent"
    description = "Designs 3 portfolio projects to build for maximum interview impact"

    def build_prompt(self, context: dict) -> str:
        profile = context["profile"]
        discovery = context["results"].get("discovery", "")
        skill_gaps = context["results"].get("skill_gap", "")
        learning_path = context["results"].get("learning_path", "")

        return f"""
You are a senior engineer and hiring manager who reviews portfolios.
Design 3 portfolio projects that will genuinely impress interviewers
for a tier-3 engineering student.

STUDENT PROFILE:
- Branch: {profile.get('branch', 'CSE')}
- Known Skills: {profile.get('known_languages', 'None')} | {profile.get('known_tools', 'None')}
- Projects done so far: {profile.get('projects_done', 'None')}
- Target companies: {profile.get('target_companies', 'Any good company')}
- Months available: {profile.get('months_to_placement', '12')}

RECOMMENDED DOMAIN:
{discovery[:200]}

SKILLS BEING LEARNED:
{skill_gaps[:300]}

RULES FOR PROJECTS:
1. Must be completable in 2-4 weeks each
2. Must use skills from their learning plan
3. Must solve a REAL problem (not tutorial clones)
4. Must have clear GitHub README potential
5. Project 1 = easier, Project 3 = impressive

FORMAT EXACTLY LIKE THIS:

💼 YOUR PORTFOLIO PROJECTS
════════════════════════════

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PROJECT 1: [Catchy Project Name]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎯 Problem it solves: [One clear sentence]
🛠️  Tech stack: [Specific technologies]
⭐ What makes it impressive: [What differentiates it from tutorials]
📋 Core features to build:
   • Feature 1: [specific]
   • Feature 2: [specific]  
   • Feature 3: [specific]
⏱️  Build time: [X weeks] at [Y hours/day]
📁 GitHub README hook: "[One sentence that would make a recruiter click]"
🎤 How to explain in interview: "[30-second pitch]"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PROJECT 2: [Catchy Project Name]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[Same format - medium difficulty]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PROJECT 3: [Catchy Project Name] ⭐ SHOWSTOPPER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
[Same format - most impressive, uses AI/real data/real impact]

💡 PORTFOLIO STRATEGY:
   • Build order: [1 → 2 → 3, explain why]
   • GitHub profile tip: [specific advice]
   • How to present these in resume: [specific guidance]
   • Which project to lead with: [Project X, because...]
"""
