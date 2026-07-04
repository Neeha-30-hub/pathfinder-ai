"""
agents/agent7_planb.py
=======================
PlanBAgent - Prepares backup career strategy if primary domain fails.

INPUT:  Full context from all 6 previous agents
OUTPUT: Realistic Plan B with timeline and action steps

WHY THIS EXISTS:
  Not every student gets their dream domain job.
  Having a clear Plan B removes panic and keeps students
  moving forward. This agent gives specific, dignified
  alternatives - not just "try again next year".

PHILOSOPHY:
  Plan B isn't failure. It's strategy.
"""

from core.base_agent import BaseAgent


class PlanBAgent(BaseAgent):
    """
    Agent 7: Prepares backup career strategy.
    Realistic, dignified alternatives with clear action steps.
    """

    agent_name = "PlanBAgent"
    description = "Prepares your backup career plan if primary domain doesn't work out"

    def build_prompt(self, context: dict) -> str:
        profile = context["profile"]
        discovery = context["results"].get("discovery", "")
        reality = context["results"].get("reality_check", "")
        skill_gaps = context["results"].get("skill_gap", "")

        return f"""
You are a career strategist who genuinely cares about students succeeding,
even when things don't go according to plan.

This student has a primary career plan. Your job is to design a REALISTIC,
DIGNIFIED Plan B in case:
- They don't crack placements in their primary domain
- Job market changes in that domain
- They need income before their ideal job comes

This is NOT about giving up. This is strategic career planning.

STUDENT CONTEXT:
- Branch: {profile.get('branch', 'CSE')}
- Primary domain interest: {profile.get('interest_domains', 'Not sure')}
- College Tier: {profile.get('college_tier', '3')}
- Skills: {profile.get('known_languages', 'None')}
- Months to placement: {profile.get('months_to_placement', '12')}
- Biggest fear: {profile.get('biggest_fear', 'Not getting placed')}

REALITY CHECK SCORE:
{reality[:300]}

PRIMARY DOMAIN RECOMMENDATION:
{discovery[:200]}

FORMAT EXACTLY LIKE THIS:

🔄 PLAN B - YOUR BACKUP CAREER STRATEGY
══════════════════════════════════════════

📌 TRIGGER CONDITIONS (when to activate Plan B):
   Activate Plan B if by [Month X]:
   • [Specific condition 1 - e.g., "No interview calls after 50 applications"]
   • [Specific condition 2]
   • [Specific condition 3]
   DO NOT give up before these conditions are met. Plan A first.

🅱️  PLAN B OPTION 1: [Alternative Role Name]
   Why this works for you: [specific to their profile]
   Salary range: [realistic range in LPA for India]
   Skills overlap with Plan A: [X]% - [what transfers]
   Additional skills needed: [1-2 quick things to add]
   Timeline to job-ready: [X months from now]
   Companies hiring this role: [specific companies]
   Action step TODAY: [one specific thing to do]

🅱️  PLAN B OPTION 2: [Alternative Role Name]
   [Same format]

🅱️  PLAN B OPTION 3: [Freelance/Startup/Upskill path]
   [Same format - this should be the "buy time" option]

⏱️  PARALLEL ACTIONS (do these while pursuing Plan A):
   • [Action 1 - builds optionality without abandoning Plan A]
   • [Action 2]
   • [Action 3]

💬 HONEST PERSPECTIVE:
   [2-3 sentences: encourage them, normalize Plan B, give real hope]
   
📊 PLAN B SUCCESS STORIES:
   [1-2 real examples of tier-3 students who used a Plan B path successfully]
"""
