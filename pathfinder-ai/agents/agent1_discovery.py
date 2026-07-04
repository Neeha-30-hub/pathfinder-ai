"""
agents/agent1_discovery.py
===========================
DiscoveryAgent - Finds the student's best-fit engineering domain.

INPUT:  Student profile (branch, skills, interests, projects)
OUTPUT: Top 3 recommended domains with reasoning

LOGIC:
  Analyzes skills + interests + market demand to recommend
  the domain where the student has the highest chance of
  success given their background and time available.
"""

from core.base_agent import BaseAgent


class DiscoveryAgent(BaseAgent):
    """
    Agent 1: Discovers the student's best engineering career domain.
    Considers current skills, interests, and realistic market fit.
    """

    agent_name = "DiscoveryAgent"
    description = "Finds your best-fit engineering domain based on skills and interests"

    def build_prompt(self, context: dict) -> str:
        profile = context["profile"]

        return f"""
You are an expert career counselor for engineering students in India.
Analyze this student's profile and identify their BEST career domain.

STUDENT PROFILE:
- Branch: {profile.get('branch', 'CSE')}
- Year: {profile.get('year', '4')}
- CGPA: {profile.get('cgpa', '7.0')}
- College Tier: {profile.get('college_tier', '3')}
- Known Languages: {profile.get('known_languages', 'None')}
- Known Tools: {profile.get('known_tools', 'None')}
- Projects Done: {profile.get('projects_done', 'None')}
- Interested In: {profile.get('interest_domains', 'Not sure')}
- Target Role: {profile.get('target_role', 'Not decided')}
- Months to Placement: {profile.get('months_to_placement', '12')}

YOUR TASK:
1. Recommend TOP 3 domains (ranked best to good)
2. For each domain explain WHY it fits this student specifically
3. Be honest - don't recommend something unrealistic for their profile
4. Consider Indian job market and tier-3 college reality

FORMAT YOUR RESPONSE EXACTLY LIKE THIS:

🎯 DOMAIN DISCOVERY REPORT
═══════════════════════════

🥇 BEST FIT: [Domain Name]
   Why this fits YOU: [2-3 specific sentences based on their profile]
   Market demand: [High/Medium/Low]
   Realistic for tier-{profile.get('college_tier','3')} college: [Yes/Possible/Hard]

🥈 SECOND CHOICE: [Domain Name]
   Why this fits YOU: [2-3 specific sentences]
   Market demand: [High/Medium/Low]

🥉 THIRD CHOICE: [Domain Name]
   Why this fits YOU: [2-3 specific sentences]
   Market demand: [High/Medium/Low]

💡 HONEST INSIGHT:
   [One paragraph of honest career advice specific to this student's situation]
"""
