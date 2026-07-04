"""
agents/agent6_resume.py
========================
ResumeAgent - Builds a complete resume from the student's real skills.

INPUT:  Full profile + all previous agent outputs
OUTPUT: Complete ATS-friendly resume text + tips

APPROACH:
  Builds resume based on REAL skills and projects only.
  No fake inflation. ATS-optimized for Indian job portals.
  Structured to make tier-3 college background less of a barrier.

SECURITY NOTE:
  Resume content is generated in memory.
  Sensitive fields (phone, email) shown as placeholders
  since student will fill those in themselves.
"""

from core.base_agent import BaseAgent


class ResumeAgent(BaseAgent):
    """
    Agent 6: Builds complete ATS-friendly resume.
    Based on real skills only. Tier-3 college optimized.
    """

    agent_name = "ResumeAgent"
    description = "Builds complete resume from your real skills and projects"

    def build_prompt(self, context: dict) -> str:
        profile = context["profile"]
        discovery = context["results"].get("discovery", "")
        skill_gaps = context["results"].get("skill_gap", "")
        portfolio = context["results"].get("portfolio", "")

        # Use name if provided, else placeholder
        name = profile.get("name", "YOUR NAME")
        # Don't put real email/phone in prompt - use placeholders for security
        email_placeholder = "[your.email@gmail.com]"
        phone_placeholder = "[+91-XXXXXXXXXX]"

        return f"""
You are an expert resume writer who specializes in helping tier-3 engineering
students get shortlisted at good companies.

Build a complete, ATS-friendly resume for this student.
Use ONLY real information provided. Do NOT inflate or fabricate.

STUDENT INFO:
- Name: {name}
- Branch: {profile.get('branch', 'CSE')}
- Year/Grad: {profile.get('year', '4')}th year, 2027
- CGPA: {profile.get('cgpa', '7.0')}
- College Tier: {profile.get('college_tier', '3')}
- Known skills: {profile.get('known_languages', 'None')} | {profile.get('known_tools', 'None')}
- Existing projects: {profile.get('projects_done', 'None')}
- Target domain: {discovery[:150]}

PORTFOLIO PROJECTS BEING BUILT:
{portfolio[:400]}

FORMAT EXACTLY LIKE THIS (ready to copy-paste):

════════════════════════════════════════════════
{name}
{email_placeholder} | {phone_placeholder} | LinkedIn: [your-linkedin] | GitHub: [your-github]
════════════════════════════════════════════════

OBJECTIVE
─────────
[2-sentence career objective tailored to their domain, honest and specific]

EDUCATION
──────────
B.Tech in {profile.get('branch', 'Computer Science Engineering')}
[College Name] | Graduation: 2027 | CGPA: {profile.get('cgpa', '7.0')}

TECHNICAL SKILLS
─────────────────
Languages:    [list from profile]
Frameworks:   [list relevant ones]
Tools:        [list from profile]
Platforms:    GitHub | Kaggle | [others relevant]

PROJECTS
─────────
[Project 1 Name] | [Tech Stack] | [Month Year]
• [Bullet 1: What it does - action verb + impact]
• [Bullet 2: Technical challenge solved]
• [Bullet 3: Result or metric if possible]
GitHub: github.com/[username]/[repo-name]

[Project 2 Name] | [Tech Stack] | [Month Year]
• [Same format]

[Project 3 Name] | [Tech Stack] | [Month Year]  
• [Same format]

CERTIFICATIONS & COURSES
──────────────────────────
• [Relevant free certifications to list - suggest specific ones]
• [Kaggle certifications if applicable]
• [Google/Coursera free certs relevant to domain]

ACHIEVEMENTS
─────────────
• [Any hackathons, competitions, or academic achievements to mention]
• Completed Google AI Agents Vibe Coding Capstone (2026)

════════════════════════════════════════════════

📋 RESUME TIPS FOR YOUR PROFILE:
• [Specific tip 1 for tier-3 students]
• [Specific tip 2 for ATS optimization]
• [Specific tip 3 for their target companies]

⚠️  BEFORE SENDING: Fill in [placeholders] with your real details.
"""
