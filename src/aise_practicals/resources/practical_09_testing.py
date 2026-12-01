"""
Practical 9: AI Unit Test Generation and Bug Detection.

Overview:
---------
Accepts Python source code and produces:
  1. Logical bug analysis
  2. Edge cases to test
  3. Suggested code corrections
  4. Expected results explanation
  5. Complete `unittest` / `pytest` test suite

Security Rule:
--------------
This program NEVER automatically executes untrusted input or AI-generated
test code. All generated code is displayed for manual review.

API & Offline Support:
----------------------
- Uses `google-genai` (`gemini-3.8-flash`) with `GEMINI_API_KEY` or `openai`
  with `OPENAI_API_KEY`.
- Includes a clearly labelled Offline Demonstration Mode.

Sample Input & Expected Output:
-------------------------------
Input:
    def calculate_average(numbers):
        return sum(numbers) / len(numbers)
Output:
    Detects ZeroDivisionError on empty list, floating-point edge cases,
    suggests guard clause, and prints a complete `unittest` test suite.
"""

import os
from typing import Optional


SAMPLE_BUGGY_FUNCTION = """def calculate_average(numbers):
    total = 0
    for i in range(1, len(numbers)):  # Bug: skips index 0!
        total += numbers[i]
    return total / len(numbers)       # Bug: ZeroDivisionError if empty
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


def analyze_and_generate_tests(
    source_code: str,
    framework: str = "unittest",
    offline_demo: bool = False,
) -> str:
    """Analyze Python code for bugs and generate unit tests without executing it."""
    if not source_code.strip():
        raise ValueError("Source code cannot be empty.")

    prompt = (
        f"Analyze the following Python code and generate {framework} test cases.\n"
        "Include:\n"
        "1. Logical Bugs Found\n"
        "2. Edge Cases\n"
        "3. Suggested Corrections\n"
        "4. Expected Results\n"
        "5. Complete Test Code\n\n"
        f"```python\n{source_code}\n```"
    )
    if not offline_demo:
        result = _call_ai_api(prompt)
        if result:
            return result

    return """[OFFLINE DEMONSTRATION MODE — Test & Bug Report (Not Executed)]

### 1. Logical Bugs Found
1. **Off-by-one loop start (`range(1, len(numbers))`):** Skips the first element `numbers[0]`, producing an incorrect average.
2. **Division by zero:** Calling `calculate_average([])` raises `ZeroDivisionError`.

### 2. Edge Cases to Cover
- Empty list `[]` (should raise `ValueError` with a clear message).
- Single-element list `[42]` (expected: `42.0`).
- Negative numbers `[-5, 5]` (expected: `0.0`).
- Floating-point values `[1.5, 2.5]`.

### 3. Suggested Correction
```python
def calculate_average(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("numbers cannot be empty.")
    return sum(numbers) / len(numbers)
```

### 4. Expected Results
- `[10, 20, 30]` -> `20.0`
- `[5]` -> `5.0`
- `[]` -> raises `ValueError`

### 5. Generated `unittest` Test Code
```python
import unittest

class TestCalculateAverage(unittest.TestCase):
    def test_standard_list(self):
        self.assertAlmostEqual(calculate_average([10, 20, 30]), 20.0)

    def test_single_element(self):
        self.assertAlmostEqual(calculate_average([42]), 42.0)

    def test_negative_numbers(self):
        self.assertAlmostEqual(calculate_average([-5, 5]), 0.0)

    def test_empty_list_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_average([])

if __name__ == "__main__":
    unittest.main()
```
"""


def main() -> None:
    """Interactive CLI for Practical 9."""
    print("=== Practical 9: AI Unit Test Generation & Bug Detection ===")
    offline = (input("Run in Offline Demonstration Mode? [Y/n]: ").strip().lower()) in ("", "y", "yes")
    print("\nAnalyzing sample function:\n" + SAMPLE_BUGGY_FUNCTION)

    try:
        report = analyze_and_generate_tests(SAMPLE_BUGGY_FUNCTION, offline_demo=offline)
        print(report)
    except ValueError as exc:
        print(f"Input Error: {exc}")


if __name__ == "__main__":
    main()
