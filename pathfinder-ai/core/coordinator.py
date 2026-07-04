"""
core/coordinator.py
====================
CoordinatorAgent - The brain that connects all 7 agents.

DESIGN:
  Runs agents in logical sequence where each agent's output
  feeds into the next agent's input. This is the multi-agent
  pipeline pattern from Google ADK.

AGENT PIPELINE:
  Profile
    → Agent1: Discovery       (best domain)
    → Agent2: RealityCheck    (job market truth)
    → Agent3: SkillGap        (what's missing)
    → Agent4: LearningPath    (day-by-day plan)
    → Agent5: PortfolioBuilder(3 projects to build)
    → Agent6: Resume          (resume from real skills)
    → Agent7: PlanB           (backup if domain fails)
    → Final Output
"""

import asyncio
from agents.agent1_discovery import DiscoveryAgent
from agents.agent2_reality_check import RealityCheckAgent
from agents.agent3_skill_gap import SkillGapAgent
from agents.agent4_learning_path import LearningPathAgent
from agents.agent5_portfolio import PortfolioBuilderAgent
from agents.agent6_resume import ResumeAgent
from agents.agent7_planb import PlanBAgent


class CoordinatorAgent:
    """
    Orchestrates all 7 PATHFINDER agents in sequence.
    Passes context between agents so each builds on previous output.
    """

    def __init__(self, session):
        self.session = session

        # Initialize all 7 agents
        self.agents = {
            "discovery":        DiscoveryAgent(),
            "reality_check":    RealityCheckAgent(),
            "skill_gap":        SkillGapAgent(),
            "learning_path":    LearningPathAgent(),
            "portfolio":        PortfolioBuilderAgent(),
            "resume":           ResumeAgent(),
            "plan_b":           PlanBAgent(),
        }

    async def run(self, profile: dict) -> dict:
        """
        Run all 7 agents in sequence.
        Each agent receives profile + all previous results.
        Returns complete PATHFINDER output.
        """
        context = {"profile": profile, "results": {}}

        agent_sequence = [
            ("discovery",       "🔍 Agent 1: Discovering your best domain..."),
            ("reality_check",   "📊 Agent 2: Checking job market reality..."),
            ("skill_gap",       "🎯 Agent 3: Identifying your skill gaps..."),
            ("learning_path",   "📅 Agent 4: Building your learning plan..."),
            ("portfolio",       "💼 Agent 5: Designing portfolio projects..."),
            ("resume",          "📄 Agent 6: Crafting your resume..."),
            ("plan_b",          "🔄 Agent 7: Preparing your Plan B..."),
        ]

        for agent_key, status_msg in agent_sequence:
            print(f"   {status_msg}")
            agent = self.agents[agent_key]
            result = await agent.run(context)
            context["results"][agent_key] = result

        print("\n   ✅ All 7 agents complete!\n")
        return context["results"]
