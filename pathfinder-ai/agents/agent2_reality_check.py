"""
agents/agent2_reality_check.py
================================
RealityCheckAgent - Gives an honest job readiness score.

INPUT:  Profile + Agent1's domain recommendations
OUTPUT: Job readiness score (0-100) + honest assessment

PHILOSOPHY:
  Students deserve the truth. This agent doesn't sugarcoat.
  It gives a real score and explains exactly what's holding
  the student back and what's working in their favor.
"""

from core.base_agent import BaseAgent


class RealityCheckAgent(BaseAgent):
    """
    Agent 2: Honest job market reality check.
    Gives a readiness score and brutally honest assessment.
    """

    agent_name = "RealityCheckAgent"
    description = "Gives honest job readiness score and market reality"

    def build_prompt(self, context: dict) -> str:
        profile = context["profile"]
        # Use Agent 1's output as context
        discovery_result = context["results"].get("discovery", "Not available")

        return f"""
You are a brutally honest placement officer who has seen thousands of students.
Your job is to give this student their REAL job readiness score.
Do NOT sugarcoat. Students need truth, not comfort.

STUDENT PROFILE:
- Branch: {profile.get('branch', 'CSE')}
- Year: {profile.get('year', '4')} 
- CGPA: {profile.get('cgpa', '7.0')}
- College Tier: {profile.get('college_tier', '3')}
- Skills: {profile.get('known_languages', 'None')} | {profile.get('known_tools', 'None')}
- Projects: {profile.get('projects_done', 'None')}
- Target: {profile.get('target_companies', 'Any good company')}
- Months available: {profile.get('months_to_placement', '12')}
- Biggest fear: {profile.get('biggest_fear', 'Not getting placed')}

RECOMMENDED DOMAIN FROM AGENT 1:
{discovery_result[:500]}

YOUR TASK:
Give an honest job readiness score out of 100 and explain it clearly.
Consider: skills, projects, CGPA, college tier, target companies.

FORMAT EXACTLY LIKE THIS:

📊 REALITY CHECK REPORT
════════════════════════

⚡ JOB READINESS SCORE: [X]/100

📈 SCORE BREAKDOWN:
   Skills Match:      [X]/25  → [one line explanation]
   Project Quality:   [X]/25  → [one line explanation]
   Market Profile:    [X]/25  → [one line explanation]
   Time & Effort:     [X]/25  → [one line explanation]

✅ WHAT'S WORKING FOR YOU:
   • [specific strength 1]
   • [specific strength 2]
   • [specific strength 3]

⚠️  WHAT'S WORKING AGAINST YOU:
   • [specific challenge 1]
   • [specific challenge 2]
   • [specific challenge 3]

🎯 REALISTIC TARGET COMPANIES (given your current profile):
   • Tier 1 reach: [company names - honest assessment]
   • Tier 2 target: [company names - most realistic]
   • Tier 3 backup: [company names - safe options]

💬 HONEST MESSAGE:
   [2-3 sentences of direct, caring, honest advice]
"""
