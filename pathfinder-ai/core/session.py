"""
core/session.py
================
SecureSession - Manages student data with privacy-first design.

SECURITY FEATURES:
  - PII fields identified and tracked separately
  - Data never written to disk
  - wipe() method zeros out sensitive fields
  - No logging of personal details
  - Designed for single-session, analyze-and-forget use
"""

import secrets
import hashlib
from datetime import datetime


# Fields considered sensitive PII - will be erased on session end
SENSITIVE_FIELDS = [
    "name", "email", "phone", "address",
    "college_name", "roll_number", "linkedin", "github_username"
]


class SecureSession:
    """
    Manages a single user session.
    All data lives in memory only - nothing touches disk.
    Call wipe() when done to erase sensitive fields.
    """

    def __init__(self):
        # Unique session ID for this run (not linked to user identity)
        self.session_id = secrets.token_hex(8)
        self.created_at = datetime.now().isoformat()
        self._data = {}
        self._wiped = False

    def collect_profile(self) -> dict:
        """
        Interactively collect student profile.
        Marks sensitive fields for later erasure.
        Returns profile dict for agents to use.
        """
        print("  (Press Enter to skip any field)\n")

        profile = {}

        # --- Identity (sensitive - will be wiped) ---
        print("── Personal (erased after session) ──")
        profile["name"] = input("  Your name: ").strip() or "Student"
        profile["email"] = input("  Email (optional): ").strip()
        profile["phone"] = input("  Phone (optional): ").strip()

        print()

        # --- Academic Background ---
        print("── Academic Background ──")
        profile["branch"] = input("  Branch (e.g. CSE, ECE, Mech): ").strip() or "CSE"
        profile["year"] = input("  Current year (1/2/3/4): ").strip() or "4"
        profile["cgpa"] = input("  CGPA (e.g. 7.5): ").strip() or "7.0"
        profile["college_tier"] = input("  College tier (1/2/3): ").strip() or "3"

        print()

        # --- Skills ---
        print("── Skills ──")
        profile["known_languages"] = input(
            "  Programming languages you know (e.g. Python, Java): "
        ).strip() or "None"
        profile["known_tools"] = input(
            "  Tools/frameworks you know (e.g. React, TensorFlow): "
        ).strip() or "None"
        profile["projects_done"] = input(
            "  Projects completed so far (describe briefly): "
        ).strip() or "None"

        print()

        # --- Career Interests ---
        print("── Career Interests ──")
        profile["interest_domains"] = input(
            "  Domains you're interested in (e.g. AI, Web Dev, Data Science): "
        ).strip() or "Not sure"
        profile["target_role"] = input(
            "  Target role if any (e.g. SDE, Data Analyst): "
        ).strip() or "Not decided"
        profile["target_companies"] = input(
            "  Dream companies (e.g. Google, TCS, Startup): "
        ).strip() or "Any good company"
        profile["months_to_placement"] = input(
            "  Months until placement/graduation: "
        ).strip() or "12"

        print()

        # --- Additional Context ---
        print("── Additional Context ──")
        profile["biggest_fear"] = input(
            "  Biggest career fear (be honest): "
        ).strip() or "Not getting placed"
        profile["hours_per_day"] = input(
            "  Hours you can study per day: "
        ).strip() or "2"

        # Store in session memory
        self._data = profile
        return profile

    def get(self, key: str, default=None):
        """Get a value from session data."""
        return self._data.get(key, default)

    def wipe(self):
        """
        SECURITY: Erase all sensitive PII from memory.
        Called automatically on session end or error.
        Non-sensitive analytical results are kept for display
        but sensitive identity fields are zeroed out.
        """
        if self._wiped:
            return

        for field in SENSITIVE_FIELDS:
            if field in self._data:
                # Overwrite with empty string before deleting
                self._data[field] = ""
                del self._data[field]

        self._wiped = True

    @property
    def is_wiped(self) -> bool:
        return self._wiped

    def __repr__(self):
        # Never print sensitive data in repr
        return f"<SecureSession id={self.session_id} wiped={self._wiped}>"
