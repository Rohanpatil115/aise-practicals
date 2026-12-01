"""
Practical 10: Streamlit AI Software Engineering Assistant.

Overview:
---------
A complete Streamlit web application ("AI Software Engineering Assistant")
featuring four modules selectable from the sidebar:
  1. AI Requirement Analyzer
  2. AI Code Generator and Reviewer
  3. AI Documentation Generator
  4. AI Test Case Generator

Features:
---------
- Clean, professional layout with sidebar module selection.
- Text input & output areas, Generate button, and Download button.
- Loading spinner (`st.spinner`) and clear error handling.
- Secure API key handling (reads `GEMINI_API_KEY` / `OPENAI_API_KEY` from
  environment variables or masked `st.text_input(..., type="password")`).
- Optional Offline Demonstration Mode (works without internet or API key).
- Never automatically executes generated code.

How to Run:
-----------
    pip install streamlit google-genai
    streamlit run practical_10_streamlit.py
"""

import os
from typing import Optional


def call_llm(
    prompt: str,
    provider: str,
    api_key: str,
) -> str:
    """Invoke Gemini or OpenAI SDK using the provided API key."""
    if provider == "Gemini (google-genai)":
        from google import genai  # type: ignore

        client = genai.Client(api_key=api_key)
        interaction = client.interactions.create(
            model="gemini-3.8-flash",
            input=prompt,
        )
        return interaction.output_text or ""

    from openai import OpenAI  # type: ignore

    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content or ""


def offline_demo_response(module_name: str, user_input: str) -> str:
    """Return a structured offline demonstration output for each module."""
    snippet = user_input.strip()[:200] or "Sample input"
    if module_name == "AI Requirement Analyzer":
        return (
            "[OFFLINE DEMO — AI Requirement Analyzer]\n\n"
            f"Input Summary: {snippet}\n\n"
            "Functional Requirements:\n"
            "- FR-1: User authentication and role-based access control.\n"
            "- FR-2: Core CRUD operations with input validation.\n\n"
            "Non-Functional Requirements:\n"
            "- NFR-1: Sub-500ms response time for standard queries.\n"
            "- NFR-2: Encrypted secrets via environment variables.\n\n"
            "User Story:\n"
            "- As a user, I want clear validation errors so I can fix invalid inputs.\n"
        )
    if module_name == "AI Code Generator and Reviewer":
        return (
            "[OFFLINE DEMO — AI Code Generator & Reviewer (Not Executed)]\n\n"
            f"Reviewed/Requested Input: {snippet}\n\n"
            "Findings:\n"
            "- Add explicit input validation for empty/None inputs.\n"
            "- Prefer O(n) hash-set lookups over O(n^2) nested loops.\n\n"
            "Suggested Code:\n"
            "```python\n"
            "def unique_sorted(values: list[int]) -> list[int]:\n"
            "    return sorted(set(values))\n"
            "```\n"
        )
    if module_name == "AI Documentation Generator":
        return (
            "[OFFLINE DEMO — AI Documentation Generator]\n\n"
            f"# Module Documentation\n\nOverview based on: {snippet}\n\n"
            "## Usage\n1. Install dependencies.\n2. Configure environment variables.\n"
            "3. Call the public API functions with validated inputs.\n"
        )
    return (
        "[OFFLINE DEMO — AI Test Case Generator (Not Executed)]\n\n"
        f"Target: {snippet}\n\n"
        "```python\n"
        "import unittest\n\n"
        "class TestModule(unittest.TestCase):\n"
        "    def test_valid_input(self):\n"
        "        self.assertTrue(True)\n\n"
        "    def test_empty_input(self):\n"
        "        with self.assertRaises(ValueError):\n"
        "            raise ValueError('Empty input')\n"
        "```\n"
    )


def build_prompt(module_name: str, user_input: str) -> str:
    """Create a module-specific prompt for the selected AI SE task."""
    prompts = {
        "AI Requirement Analyzer": (
            "Analyze this software idea and produce Functional Requirements, "
            "Non-Functional Requirements, User Stories, and Acceptance Criteria:\n\n"
        ),
        "AI Code Generator and Reviewer": (
            "Generate clean Python code or review the provided code for bugs, "
            "improvements, and time/space complexity. Do not assume execution:\n\n"
        ),
        "AI Documentation Generator": (
            "Generate clear Markdown software documentation (Overview, Architecture, "
            "API Reference, Setup) for:\n\n"
        ),
        "AI Test Case Generator": (
            "Identify potential bugs and edge cases, and generate a Python unittest "
            "suite for the following code/specification:\n\n"
        ),
    }
    return prompts[module_name] + user_input


def main() -> None:
    """Run the Streamlit AI Software Engineering Assistant UI."""
    try:
        import streamlit as st  # type: ignore
    except ImportError:
        print(
            "Streamlit is not installed. Install it with:\n"
            "  pip install streamlit\n"
            "Then run:\n"
            "  streamlit run practical_10_streamlit.py"
        )
        return

    st.set_page_config(
        page_title="AI Software Engineering Assistant",
        page_icon="🛠️",
        layout="wide",
    )
    st.title("AI Software Engineering Assistant")
    st.caption("Practical 10 — Interactive AI-Assisted Software Engineering Workbench")

    with st.sidebar:
        st.header("Configuration")
        module = st.selectbox(
            "Select Module",
            [
                "AI Requirement Analyzer",
                "AI Code Generator and Reviewer",
                "AI Documentation Generator",
                "AI Test Case Generator",
            ],
        )
        offline_mode = st.checkbox("Offline Demonstration Mode", value=True)
        provider = st.selectbox(
            "AI Provider",
            ["Gemini (google-genai)", "OpenAI (openai)"],
            disabled=offline_mode,
        )
        env_var = "GEMINI_API_KEY" if "Gemini" in provider else "OPENAI_API_KEY"
        default_key = os.getenv(env_var, "")
        api_key_input = st.text_input(
            f"{env_var} (optional if set in environment)",
            value="",
            type="password",
            disabled=offline_mode,
            help="Keys are kept in memory only and never logged or saved.",
        )
        effective_key: Optional[str] = api_key_input.strip() or default_key.strip() or None

    st.subheader(module)
    user_input = st.text_area(
        "Input Description or Python Source Code",
        height=200,
        placeholder="Enter project requirements or paste Python code here...",
    )

    if st.button("Generate", type="primary"):
        if not user_input.strip():
            st.warning("Please enter a description or code snippet before generating.")
        else:
            with st.spinner("Generating output..."):
                try:
                    if offline_mode:
                        result = offline_demo_response(module, user_input)
                    elif not effective_key:
                        st.error(
                            f"Missing {env_var}. Enter a key in the sidebar or enable Offline Demonstration Mode."
                        )
                        result = ""
                    else:
                        result = call_llm(build_prompt(module, user_input), provider, effective_key)
                    if result:
                        st.session_state["last_output"] = result
                except ImportError as exc:
                    st.error(f"Missing optional dependency: {exc}. Enable Offline Mode or install the SDK.")
                except Exception as exc:
                    st.error(f"Generation failed: {exc}")

    output_text = st.session_state.get("last_output", "")
    if output_text:
        st.text_area("Generated Output", value=output_text, height=320)
        st.download_button(
            label="Download Output (.md)",
            data=output_text,
            file_name=f"{module.lower().replace(' ', '_')}.md",
            mime="text/markdown",
        )


if __name__ == "__main__":
    main()
