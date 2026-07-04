"""
agents/agent4_learning_path.py
================================
LearningPathAgent - Creates a realistic day-by-day learning plan.

INPUT:  Profile + Skill Gaps (Agent3) + Hours available per day
OUTPUT: Week-by-week structured learning roadmap with free resources

DESIGN PRINCIPLE:
  Plans must be REALISTIC for a tier-3 student with limited time.
  Only free resources. Specific daily tasks, not vague goals.
  Built around the student's actual available hours.
"""

from core.base_agent import BaseAgent


class LearningPathAgent(BaseAgent):
    """
    Agent 4: Builds personalized day-by-day learning roadmap.
    Uses only free resources. Realistic given student's constraints.
    """

    agent_name = "LearningPathAgent"
    description = "Creates a realistic day-by-day learning plan with free resources"

    def build_prompt(self, context: dict) -> str:
        profile = context["profile"]
        skill_gaps = context["results"].get("skill_gap", "")

        hours_per_day = profile.get("hours_per_day", "2")
        months = profile.get("months_to_placement", "12")

        return f"""
You are a learning coach who specializes in helping tier-3 engineering students
get placed in good companies using only FREE resources.

STUDENT CONSTRAINTS:
- Available time: {hours_per_day} hours per day
- Total time: {months} months until placement
- College: Tier {profile.get('college_tier', '3')}
- Branch: {profile.get('branch', 'CSE')}

SKILL GAPS TO FILL:
{skill_gaps[:600]}

YOUR TASK:
Create a REALISTIC week-by-week learning plan.
Use ONLY free resources (YouTube, freeCodeCamp, official docs, Kaggle).
Be specific about what to do each week, not vague goals.

FORMAT EXACTLY LIKE THIS:

📅 YOUR PERSONALIZED LEARNING ROADMAP
═══════════════════════════════════════
Total Duration: {months} months | {hours_per_day} hours/day

PHASE 1: FOUNDATION (Weeks 1-4)
─────────────────────────────────
Week 1: [Topic Name]
  Day 1-2: [Specific task] → Resource: [Free link/channel name]
  Day 3-4: [Specific task] → Resource: [Free link/channel name]
  Day 5-6: [Specific task] → Resource: [Free link/channel name]
  Day 7:   [Practice/revision task]
  ✅ Week 1 goal: [One measurable outcome]

Week 2: [Topic Name]
  Day 1-2: [Specific task] → Resource: [Free link/channel name]
  Day 3-4: [Specific task] → Resource: [Free link/channel name]
  Day 5-6: [Specific task] → Resource: [Free link/channel name]
  Day 7:   [Practice/revision task]
  ✅ Week 2 goal: [One measurable outcome]

Week 3: [Topic Name]
  [same format]

Week 4: [Topic Name]
  [same format]

PHASE 2: SKILL BUILDING (Weeks 5-8)
──────────────────────────────────────
[Continue same format for 4 more weeks]

PHASE 3: PROJECT + INTERVIEW PREP (Weeks 9-12)
─────────────────────────────────────────────────
[Focus on building projects and interview preparation]

📚 FREE RESOURCE MASTER LIST:
  • YouTube: [channel names relevant to domain]
  • Practice: [platform names - LeetCode free, HackerRank, etc.]
  • Courses: [specific free courses]
  • Communities: [Discord/Reddit communities to join]

⚡ DAILY ROUTINE TEMPLATE ({hours_per_day} hours):
  [Minute-by-minute breakdown of how to use study time effectively]
"""
