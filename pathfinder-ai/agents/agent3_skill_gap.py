"""
agents/agent3_skill_gap.py
===========================
SkillGapAgent - Identifies exact skill gaps for target domain.

INPUT:  Profile + Domain (Agent1) + Reality Score (Agent2)
OUTPUT: Priority-ordered list of skills to learn

APPROACH:
  Compares what the student HAS vs what the market NEEDS
  for their recommended domain. Prioritizes by impact -
  which skills will move the needle most in least time.
"""

from core.base_agent import BaseAgent


class SkillGapAgent(BaseAgent):
    """
    Agent 3: Identifies skill gaps with priority ranking.
    Focuses on highest-impact skills given time constraints.
    """

    agent_name = "SkillGapAgent"
    description = "Identifies exact skill gaps and prioritizes what to learn"

    def build_prompt(self, context: dict) -> str:
        profile = context["profile"]
        discovery = context["results"].get("discovery", "")
        reality = context["results"].get("reality_check", "")

        return f"""
You are a senior technical interviewer at a top tech company.
Identify the EXACT skill gaps this student needs to fill for their target domain.
Be specific - name actual technologies, not vague categories.

STUDENT CURRENT SKILLS:
- Languages: {profile.get('known_languages', 'None')}
- Tools: {profile.get('known_tools', 'None')}
- Projects: {profile.get('projects_done', 'None')}
- Hours per day available: {profile.get('hours_per_day', '2')}
- Months available: {profile.get('months_to_placement', '12')}

RECOMMENDED DOMAIN: 
{discovery[:300]}

REALITY CHECK SCORE:
{reality[:300]}

YOUR TASK:
List exact skill gaps, prioritized by impact.
Be specific - say "Learn FastAPI" not "learn backend".

FORMAT EXACTLY LIKE THIS:

🎯 SKILL GAP ANALYSIS
══════════════════════

🔴 CRITICAL GAPS (learn these FIRST - without these, no job):
   1. [Specific skill] → Why critical: [one line] | Time to learn: [X weeks]
   2. [Specific skill] → Why critical: [one line] | Time to learn: [X weeks]
   3. [Specific skill] → Why critical: [one line] | Time to learn: [X weeks]

🟡 IMPORTANT GAPS (learn these SECOND - will significantly boost chances):
   4. [Specific skill] → Why important: [one line] | Time to learn: [X weeks]
   5. [Specific skill] → Why important: [one line] | Time to learn: [X weeks]
   6. [Specific skill] → Why important: [one line] | Time to learn: [X weeks]

🟢 BONUS SKILLS (learn if time allows - will make you stand out):
   7. [Specific skill] → Why valuable: [one line] | Time to learn: [X weeks]
   8. [Specific skill] → Why valuable: [one line] | Time to learn: [X weeks]

✅ SKILLS YOU ALREADY HAVE (give yourself credit):
   • [skill 1] - [how it helps]
   • [skill 2] - [how it helps]

⏱️  TOTAL TIME ESTIMATE:
   Critical gaps: [X] weeks
   Important gaps: [X] weeks
   Total recommended: [X] weeks
   Given {profile.get('months_to_placement', '12')} months: [Feasible/Tight/Very Tight]
"""
