"""
Practical 8: AI Code Generation and Code Review.

Overview:
---------
Supports two core AI-assisted software engineering workflows:
  1. Code Generation: Accept a programming requirement and generate clean Python code.
  2. Code Review: Accept existing Python source code, identify potential bugs,
     suggest improvements, analyze time/space complexity, and present improved code.

Security Rule:
--------------
This program NEVER automatically executes AI-generated or user-submitted code.
Generated code is only displayed for human inspection.

API & Offline Support:
----------------------
- Uses `google-genai` (`gemini-3.8-flash`) with `GEMINI_API_KEY` or `openai`
  with `OPENAI_API_KEY`.
- Includes a clearly labelled Offline Demonstration Mode.

Sample Input & Expected Output:
-------------------------------
Input (Review):
    def find_duplicates(nums):
        dups = []
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    dups.append(nums[i])
        return dups
Output:
    Identifies O(n^2) complexity and duplicate entries in `dups`, suggests
    O(n) set-based approach, and prints improved code without executing it.
"""

import os
from typing import Optional


SAMPLE_CODE_FOR_REVIEW = """def find_duplicates(nums):
    dups = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                dups.append(nums[i])
    return dups
"""


def _call_ai_api(prompt: str, provider: Optional[str] = None) -> Optional[str]:
    """Call Gemini or OpenAI if credentials and SDK are available; else return None."""
    gemini_key = os.getenv("GEMINI_API_KEY", "").strip()
    openai_key = os.getenv("OPENAI_API_KEY", "").strip()
    chosen = (provider or "").strip().lower()
    if not chosen:
        chosen = "gemini" if gemini_key else ("openai" if openai_key else "")

    if chosen == "gemini" and gemini_key:
        try:
            from google import genai  # type: ignore

            client = genai.Client(api_key=gemini_key)
            interaction = client.interactions.create(
                model="gemini-3.8-flash",
                input=prompt,
            )
            return interaction.output_text
        except Exception as exc:
            print(f"Gemini API unavailable ({exc}). Using Offline Demonstration Mode.\n")
            return None

    if chosen == "openai" and openai_key:
        try:
            from openai import OpenAI  # type: ignore

            client = OpenAI(api_key=openai_key)
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
            )
            return resp.choices[0].message.content
        except Exception as exc:
            print(f"OpenAI API unavailable ({exc}). Using Offline Demonstration Mode.\n")
            return None

    return None


def generate_code(requirement: str, offline_demo: bool = False) -> str:
    """Generate Python code from a requirement without executing it."""
    if not requirement.strip():
        raise ValueError("Programming requirement cannot be empty.")

    prompt = (
        "Write clean, well-documented Python 3 code with type hints for this requirement:\n"
        f"{requirement}\n"
        "Include time and space complexity in the docstring."
    )
    if not offline_demo:
        result = _call_ai_api(prompt)
        if result:
            return result

    return f"""[OFFLINE DEMONSTRATION MODE — Generated Code (Not Executed)]

# Requirement: {requirement}

def solve_requirement(items: list[int]) -> list[int]:
    \"\"\"
    Example generated implementation: return sorted unique items.
    Time Complexity : O(n log n)
    Space Complexity: O(n)
    \"\"\"
    if not isinstance(items, list):
        raise TypeError("Expected a list of integers.")
    return sorted(set(items))
"""


def review_code(source_code: str, offline_demo: bool = False) -> str:
    """Review Python source code for bugs, improvements, and complexity."""
    if not source_code.strip():
        raise ValueError("Source code to review cannot be empty.")

    prompt = (
        "Review the following Python code. List:\n"
        "1. Potential bugs or edge cases\n"
        "2. Time and space complexity analysis\n"
        "3. Suggested improvements\n"
        "4. Improved Python code\n\n"
        f"```python\n{source_code}\n```"
    )
    if not offline_demo:
        result = _call_ai_api(prompt)
        if result:
            return result

    return """[OFFLINE DEMONSTRATION MODE — Code Review (Not Executed)]

### 1. Potential Bugs & Edge Cases
- If a number appears 3+ times, `dups` will contain repeated entries of the same duplicate.
- No input validation if `nums` is `None` or non-iterable.

### 2. Time & Space Complexity
- **Current Time Complexity:** O(n^2) due to nested loops.
- **Improved Time Complexity:** O(n) using hash sets.
- **Space Complexity:** O(n) for tracking seen elements.

### 3. Suggested Improvements
- Track `seen` and `duplicates` using Python `set`s for O(1) average lookup.
- Add type hints and a concise docstring.

### 4. Improved Code
```python
def find_duplicates(nums: list[int]) -> list[int]:
    \"\"\"Return sorted unique duplicate values in O(n) average time.\"\"\"
    seen: set[int] = set()
    duplicates: set[int] = set()
    for num in nums:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    return sorted(duplicates)
```
"""


def main() -> None:
    """Interactive CLI for AI Code Generation and Code Review."""
    print("=== Practical 8: AI Code Generation & Code Review ===")
    print("1. Generate Python Code from Requirement")
    print("2. Review Existing Python Code")
    choice = input("Select option [1/2] (default 2): ").strip() or "2"
    offline = (input("Run in Offline Demonstration Mode? [Y/n]: ").strip().lower()) in ("", "y", "yes")

    try:
        if choice == "1":
            req = input("Enter requirement (blank for sample): ").strip()
            if not req:
                req = "Return sorted unique integers from an input list."
            print("\n" + generate_code(req, offline_demo=offline))
        else:
            print("\nUsing sample code for review:\n" + SAMPLE_CODE_FOR_REVIEW)
            print(review_code(SAMPLE_CODE_FOR_REVIEW, offline_demo=offline))
    except ValueError as exc:
        print(f"Input Error: {exc}")


if __name__ == "__main__":
    main()
