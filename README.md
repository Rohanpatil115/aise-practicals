# `aise-practicals` — AI in Software Engineering Laboratory CLI

A lightweight, offline-first Python CLI package containing standalone, readable source code, algorithm notes, and viva Q&A for all **10 AI in Software Engineering (AISE)** laboratory practicals.

---

## Quick Start (3 Commands)

```bash
# 1. Install
python -m pip install git+https://github.com/Rohanpatil115/aise-practicals.git

# 2. List all practicals
aise list

# 3. Print complete source code for a practical (e.g., 2a / BFS)
aise show 2a
```

If `aise` is not on your `PATH`, use the module fallback:

```bash
python -m aise_practicals list
python -m aise_practicals show 2a
```

---

## Project Overview

- **Zero core dependencies:** Uses only Python standard library modules (`argparse`, `importlib.resources`, `collections`, `heapq`, `random`).
- **Offline-first:** Works completely offline after installation. Practicals 7–10 also include an **Offline Demonstration Mode**.
- **Standalone programs:** Every practical printed by `aise show <id>` can be copied into its own `.py` file and executed independently.
- **Safe by design:** `aise show <id>` prints source code only and never executes it automatically. No API keys or secrets are embedded.
- **Cross-platform:** Tested on Windows (CMD, PowerShell, VS Code terminal), Linux, and macOS (Python 3.9+).

---

## Installation

### From GitHub
```bash
python -m pip install git+https://github.com/Rohanpatil115/aise-practicals.git
```

### From Local Source
```bash
python -m pip install .
```

### Editable / Development Install
```bash
python -m pip install -e ".[dev]"
```

### Optional Dependencies (for Practicals 7–10)
The core CLI requires **no** AI SDKs or Streamlit. Install optional extras only if you want live AI API calls or the Streamlit UI:

```bash
# Google Gemini API (google-genai >= 2.30.1)
python -m pip install "aise-practicals[gemini]"

# OpenAI API (openai >= 1.0.0)
python -m pip install "aise-practicals[openai]"

# Streamlit web UI for Practical 10
python -m pip install "aise-practicals[streamlit]"

# Both AI SDKs + Streamlit
python -m pip install "aise-practicals[all]"
```

---

## Complete Practical ID Table

| ID | Title | Aliases | Key Algorithm / Topic |
|----|-------|---------|------------------------|
| `1` | Intelligent Agent (Vacuum Cleaner) | `01`, `vacuum`, `agent`, `reflex` | Simple Reflex Agent, PEAS |
| `2a` | Breadth-First Search (BFS) | `02a`, `bfs`, `breadth-first` | `collections.deque`, level-order traversal |
| `2b` | Depth-First Search (DFS) | `02b`, `dfs`, `depth-first` | Recursion / Stack, cycle handling |
| `3` | Uniform Cost Search (UCS) | `03`, `ucs`, `uniform-cost` | `heapq`, least-cost path, non-negative weights |
| `4a` | Greedy Best-First Search | `04a`, `greedy`, `gbfs`, `best-first` | `heapq` ordered by `h(n)` |
| `4b` | A* Search | `04b`, `astar`, `a*`, `a-star` | `f(n) = g(n) + h(n)`, admissible & consistent `h` |
| `5a` | Hill Climbing: 8-Queens | `05a`, `queens`, `8queens`, `8-queens` | Attacking pairs, bounded random restarts |
| `5b` | Hill Climbing: 8-Puzzle | `05b`, `puzzle`, `8puzzle`, `8-puzzle` | Manhattan distance, inversion solvability check |
| `6a` | CSP: Map Coloring | `06a`, `map`, `coloring`, `map-coloring` | Backtracking CSP + MRV heuristic |
| `6b` | CSP: 9x9 Sudoku Solver | `06b`, `sudoku`, `csp-sudoku` | Backtracking CSP (row, column, 3x3 box) |
| `7` | AI Requirements & Documentation Generator | `07`, `srs`, `requirements`, `docs` | SRS, FR/NFR, User Stories, Acceptance Criteria |
| `8` | AI Code Generation & Code Review | `08`, `review`, `codereview`, `codegen` | Code synthesis, bug detection, complexity |
| `9` | AI Unit Test Generation & Bug Detection | `09`, `testing`, `tests`, `unittest` | `unittest` generation, edge cases, bug fixes |
| `10` | Streamlit AI Software Engineering Assistant | `10`, `streamlit`, `app`, `assistant` | 4-module interactive Streamlit workbench |

---

## CLI Commands

| Command | Description |
|---------|-------------|
| `aise list` | List all practical IDs, titles, and short descriptions |
| `aise show <id>` | Print complete Python source code for `<id>` or alias (e.g., `aise show 2a`, `aise show bfs`) |
| `aise show 2` | List available variants of Practical 2 (`2a`, `2b`) |
| `aise search <query>` | Search practicals by title, keyword, or algorithm |
| `aise info <id>` | Show objective, algorithm, time/space complexity, dependencies, and sample I/O |
| `aise notes` | Display bundled algorithm & complexity reference notes |
| `aise viva` | Display important viva questions and answers |
| `aise --help` | Show CLI usage instructions |
| `aise --version` | Show installed package version |

### Sample Terminal Output

```text
$ aise list
AISE Laboratory Practicals
==============================================================================
ID     Title                                      Description
------------------------------------------------------------------------------
1      Intelligent Agent (Vacuum Cleaner)         Simple reflex Vacuum Cleaner agent in a two-room environment.
2a     Breadth-First Search (BFS)                 Level-order graph traversal using collections.deque.
2b     Depth-First Search (DFS)                   Depth-first graph traversal using recursion and stack.
...
```

```text
$ aise info 3
Practical 3: Uniform Cost Search (UCS)
========================================================================
File            : practical_03_ucs.py
Objective       : Find the minimum-cost path between source and destination...
Algorithm       : Uniform Cost Search (Dijkstra-like Best-First by path cost g(n))
Time Complexity : O((V + E) log V)
Space Complexity: O(V)
Dependencies    : Python standard library only (heapq)
Sample I/O      : Input: Source='A', Goal='G' | Output: Path A -> C -> F -> G, Cost = 7
Aliases         : 03, ucs, uniform-cost
========================================================================
```

---

## Platform Setup

### Windows (CMD / PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install aise-practicals
aise list
```
If PowerShell blocks script activation, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` or use `python -m aise_practicals list`.

### Linux and macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install aise-practicals
aise list
```

### VS Code Usage
1. Open the workspace folder in VS Code.
2. Select the virtual environment interpreter (`Ctrl+Shift+P` -> **Python: Select Interpreter**).
3. Open the integrated terminal (`Ctrl+\``) and run `aise list` or `aise show 2a > bfs.py`.

---

## API Key Configuration (Practicals 7–10)

Copy `.env.example` to `.env` (never commit `.env`) or export environment variables in your shell:

**Windows PowerShell:**
```powershell
$env:GEMINI_API_KEY="your_gemini_api_key_here"
```

**Linux / macOS:**
```bash
export GEMINI_API_KEY="your_gemini_api_key_here"
```

If no API key is set, Practicals 7–10 automatically fall back to **Offline Demonstration Mode**.

---

## Running Practical 10 (Streamlit App)

1. Install Streamlit (and optionally an AI SDK):
   ```bash
   python -m pip install "aise-practicals[streamlit,gemini]"
   ```
2. Export the Streamlit app file or run it directly from the installed package path:
   ```bash
   aise show 10 > practical_10_streamlit.py
   streamlit run practical_10_streamlit.py
   ```
   *(On Windows PowerShell, use `aise show 10 | Out-File -Encoding utf8 practical_10_streamlit.py` to preserve UTF-8.)*

---

## Hosting & Distribution

### Method A — GitHub
1. Initialize Git and push to your repository:
   ```bash
   git init
   git add .
   git commit -m "Initial release of aise-practicals v1.0.0"
   git branch -M main
   git remote add origin https://github.com/Rohanpatil115/aise-practicals.git
   git push -u origin main
   ```
2. On any client computer with Git and Python installed:
   ```bash
   python -m pip install git+https://github.com/Rohanpatil115/aise-practicals.git
   ```

### Method B — Local Host PC (Trusted LAN)
1. Install `build` and generate the wheel and source distribution:
   ```bash
   python -m pip install build
   python -m build
   ```
   This creates `dist/aise_practicals-1.0.0-py3-none-any.whl` and `dist/aise_practicals-1.0.0.tar.gz`.
2. Serve the `dist/` directory on your trusted local network:
   ```bash
   python -m http.server 8000 --directory dist
   ```
3. Find the host PC's LAN IP (`ipconfig` on Windows, `ip addr` / `ifconfig` on Linux/macOS), e.g., `192.168.1.50`.
4. On another PC on the **same trusted LAN**, install the wheel directly:
   ```bash
   python -m pip install http://192.168.1.50:8000/aise_practicals-1.0.0-py3-none-any.whl
   ```
5. **Network & Firewall Notes:**
   - Both PCs must be on the same local subnet (no client isolation).
   - Allow inbound TCP port `8000` for Python on the **Private/LAN** firewall profile only.
   - **Never** disable your firewall or expose `python -m http.server` to the public internet. Stop the server (`Ctrl+C`) once installation is complete.

### Method C — Python Package Index (TestPyPI / PyPI)
1. Check that `aise-practicals` is available on PyPI/TestPyPI before publishing.
2. Install Twine:
   ```bash
   python -m pip install twine
   ```
3. Upload using a scoped API token (`__token__` as username, token as password, or `~/.pypirc`):
   ```bash
   # TestPyPI first
   python -m twine upload --repository testpypi dist/*

   # Production PyPI (only after explicit approval and verification)
   python -m twine upload dist/*
   ```

---

## Updating and Uninstalling

```bash
# Update from GitHub
python -m pip install --upgrade --force-reinstall git+https://github.com/Rohanpatil115/aise-practicals.git

# Uninstall
python -m pip uninstall aise-practicals
```

---

## Troubleshooting

- **`aise` is not recognized as an internal or external command:**
  Your Python `Scripts/` (Windows) or `bin/` (Linux/macOS) folder is not in `PATH`. Use `python -m aise_practicals list` instead.
- **Unicode errors on Windows CMD:**
  The CLI automatically reconfigures `stdout` to UTF-8. If redirecting output in PowerShell, use `Out-File -Encoding utf8`.
- **`Missing optional dependency` in Practicals 7–10:**
  Install extras (`pip install "aise-practicals[all]"`) or use the built-in Offline Demonstration Mode.
