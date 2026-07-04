"""
PATHFINDER AI - Multi-Agent Career Guidance System
====================================================
Kaggle x Google AI Agents Vibe Coding Capstone Hackathon
Track: Agents for Good
Builder: BTech 4th Year, Tier-3 College, 2027 Grad

ARCHITECTURE:
  CoordinatorAgent orchestrates 7 specialized agents:
  1. DiscoveryAgent       - Finds student's best domain
  2. RealityCheckAgent    - Honest job market assessment
  3. SkillGapAgent        - Identifies missing skills
  4. LearningPathAgent    - Day-by-day learning plan
  5. PortfolioBuilderAgent- 3 portfolio project ideas
  6. ResumeAgent          - Builds resume from real skills
  7. PlanBAgent           - Backup career path if needed

SECURITY:
  - All personal data processed in memory only
  - Sensitive fields erased after session ends
  - No data stored, logged, or used for training
  - Session wipe on logout

USAGE:
  python main.py
"""

import os
import sys
import asyncio
from core.coordinator import CoordinatorAgent
from core.session import SecureSession
from utils.display import print_banner, print_result


def main():
    # Reconfigure stdout to use UTF-8 to prevent encoding crashes on Windows terminals
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    print_banner()

    # Start a secure session - all data lives here and dies here
    session = SecureSession()

    try:
        print("\n📋 Tell me about yourself (this data is never stored):\n")

        # Collect student profile
        profile = session.collect_profile()

        print("\n⚙️  PATHFINDER AI is analyzing your profile...\n")
        print("   Running 7 specialized agents...\n")

        # Run all 7 agents via coordinator
        coordinator = CoordinatorAgent(session)
        result = asyncio.run(coordinator.run(profile))

        # Display full output
        print_result(result)

    except KeyboardInterrupt:
        print("\n\n🔒 Session interrupted. Wiping all data...")
    finally:
        # SECURITY: Always wipe sensitive data on exit
        session.wipe()
        print("✅ All personal data erased from memory. Session closed.\n")


if __name__ == "__main__":
    main()
