"""
utils/display.py
=================
Display utilities for PATHFINDER AI terminal output.
"""

def print_banner():
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   🧭  PATHFINDER AI  -  Career Clarity for Engineers        ║
║                                                              ║
║   Multi-Agent Career Guidance System                         ║
║   Kaggle x Google AI Agents Capstone 2026                    ║
║                                                              ║
║   7 Agents → 1 Complete Career Plan                          ║
║                                                              ║
║   🔒 Privacy: Your data is NEVER stored or shared            ║
║      All analysis happens in memory only                     ║
║      Session data erased when you exit                       ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)

def print_result(results: dict):
    agent_headers = {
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
    for key, header in agent_headers.items():
        if key in results:
            print(f"\n{'─'*65}")
            print(f"  {header}")
            print(f"{'─'*65}\n")
            print(results[key])
    print("\n" + "═"*65)
    print("  ✅  YOUR PATHFINDER REPORT IS COMPLETE")
    print("═"*65)
    print("""
📌 NEXT STEPS:
   1. Save this output (copy to a doc or file)
   2. Start with Agent 1's top domain recommendation
   3. Follow Agent 4's Week 1 plan starting tomorrow
   4. Build Agent 5's Project 1 in your first month
   5. Use Agent 6's resume template when applying

🔒 All personal data has been erased from memory.
    """)
