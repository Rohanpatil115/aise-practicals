"""
Practical 7: AI Requirements and Documentation Generator.

Overview:
---------
Accepts a software project description and generates:
  1. Software Requirements Specification (SRS) overview
  2. Functional Requirements (FR)
  3. Non-Functional Requirements (NFR)
  4. User Stories
  5. Acceptance Criteria
  6. Software Documentation outline

API & Offline Support:
----------------------
- Uses the Google Gemini SDK (`google-genai` >= 2.30.1, model `gemini-3.8-flash`)
  when `GEMINI_API_KEY` is set, or OpenAI (`openai`) when `OPENAI_API_KEY` is set.
- Reads credentials strictly from environment variables (never hardcoded).
- Includes a clearly labelled Offline Demonstration Mode when no API key or SDK
  is available.

Complexity:
- Time Complexity : O(1) network API call (or O(N) output formatting offline).
- Space Complexity: O(N) where N is the length of generated documentation.

Sample Input & Expected Output:
-------------------------------
Input : "Online Library Management System with book search, borrowing, and fines."
Output: Structured SRS with FR-1..FR-4, NFR-1..NFR-3, User Stories,
        Acceptance Criteria, and Documentation sections.
"""

import os
from typing import Optional


def call_gemini(prompt: str, api_key: str) -> str:
    """Generate text using the current Google GenAI SDK (`google-genai`)."""
    from google import genai  # type: ignore

    client = genai.Client(api_key=api_key)
    interaction = client.interactions.create(
        model="gemini-3.8-flash",
        input=prompt,
    )
    return interaction.output_text or ""


def call_openai(prompt: str, api_key: str) -> str:
    """Generate text using the OpenAI Python SDK (`openai` >= 1.0)."""
    from openai import OpenAI  # type: ignore

    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a senior software architect writing IEEE-style SRS and documentation.",
            },
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content or ""


def generate_offline_demo_srs(project_description: str) -> str:
    """Return a structured offline demonstration SRS for educational use."""
    title = project_description.strip() or "Sample Software System"
    return f"""[OFFLINE DEMONSTRATION MODE — No external AI API was called]

# Software Requirements Specification (SRS)
**Project:** {title}

## 1. Purpose & Scope
This system automates core workflows described in: "{title}". It provides
role-based access, reliable data persistence, and clear user feedback.

## 2. Functional Requirements
- **FR-1 (Authentication & Roles):** Users can register, log in, and access features based on role.
- **FR-2 (Core Entity Management):** Authorized users can create, search, update, and archive records.
- **FR-3 (Validation & Notifications):** The system validates all inputs and notifies users on state changes.
- **FR-4 (Reporting & Export):** Administrators can view summary reports and export logs.

## 3. Non-Functional Requirements
- **NFR-1 (Performance):** 95% of standard requests complete within 500 ms under normal load.
- **NFR-2 (Security):** Passwords are salted/hashed; API keys and secrets are stored in environment variables.
- **NFR-3 (Availability & Maintainability):** Modular architecture with >= 80% automated test coverage.

## 4. User Stories
- **US-1:** As a user, I want to search records by keyword so that I can find items quickly.
- **US-2:** As an admin, I want to view activity summaries so that I can monitor system health.

## 5. Acceptance Criteria (Given / When / Then)
- **AC-1 (US-1):** Given valid records exist, when the user enters a matching keyword, then matching items are displayed within 500 ms.
- **AC-2 (FR-3):** Given invalid input is submitted, when the form is posted, then a clear validation error is returned without crashing.

## 6. Software Documentation Outline
- **Architecture:** Presentation Layer -> Service Layer -> Data Layer.
- **Setup:** Configure environment variables (`.env`), install dependencies, run test suite.
- **Operations:** Health checks, structured logging, and backup schedule.
"""


def build_srs_prompt(project_description: str) -> str:
    """Construct a structured prompt for generating complete SRS artifacts."""
    return (
        "Generate a concise, well-structured Software Engineering package for the "
        "following project description:\n\n"
        f"{project_description}\n\n"
        "Include these exact sections:\n"
        "1. Software Requirements Specification (SRS) Overview\n"
        "2. Functional Requirements (FR-1, FR-2, ...)\n"
        "3. Non-Functional Requirements (NFR-1, NFR-2, ...)\n"
        "4. User Stories\n"
        "5. Acceptance Criteria (Given/When/Then)\n"
        "6. Software Documentation (Architecture, Setup, API/Usage)\n"
    )


def generate_requirements_package(
    project_description: str,
    offline_demo: bool = False,
    provider: Optional[str] = None,
) -> str:
    """
    Generate SRS and documentation using Gemini, OpenAI, or Offline Demo mode.
    """
    if not project_description.strip():
        raise ValueError("Project description cannot be empty.")

    if offline_demo:
        return generate_offline_demo_srs(project_description)

    prompt = build_srs_prompt(project_description)
    gemini_key = os.getenv("GEMINI_API_KEY", "").strip()
    openai_key = os.getenv("OPENAI_API_KEY", "").strip()

    chosen = (provider or "").strip().lower()
    if not chosen:
        chosen = "gemini" if gemini_key else ("openai" if openai_key else "offline")

    if chosen == "gemini":
        if not gemini_key:
            print("Warning: GEMINI_API_KEY not set. Falling back to Offline Demonstration Mode.\n")
            return generate_offline_demo_srs(project_description)
        try:
            return call_gemini(prompt, gemini_key)
        except ImportError:
            print("Warning: `google-genai` not installed. Falling back to Offline Demonstration Mode.\n")
            return generate_offline_demo_srs(project_description)
        except Exception as exc:
            print(f"API Error ({exc}). Falling back to Offline Demonstration Mode.\n")
            return generate_offline_demo_srs(project_description)

    if chosen == "openai":
        if not openai_key:
            print("Warning: OPENAI_API_KEY not set. Falling back to Offline Demonstration Mode.\n")
            return generate_offline_demo_srs(project_description)
        try:
            return call_openai(prompt, openai_key)
        except ImportError:
            print("Warning: `openai` not installed. Falling back to Offline Demonstration Mode.\n")
            return generate_offline_demo_srs(project_description)
        except Exception as exc:
            print(f"API Error ({exc}). Falling back to Offline Demonstration Mode.\n")
            return generate_offline_demo_srs(project_description)

    return generate_offline_demo_srs(project_description)


def main() -> None:
    """Interactive CLI entrypoint for Practical 7."""
    print("=== Practical 7: AI Requirements & Documentation Generator ===")
    desc = input(
        "Enter project description (blank for sample 'Online Library System'): "
    ).strip()
    if not desc:
        desc = "Online Library Management System with book search, borrowing, and fine calculation."

    mode = input("Run in Offline Demonstration Mode? [Y/n]: ").strip().lower()
    offline = mode in ("", "y", "yes")

    try:
        output = generate_requirements_package(desc, offline_demo=offline)
        print("\n" + output)
    except ValueError as exc:
        print(f"Input Error: {exc}")


if __name__ == "__main__":
    main()
