# AISE Laboratory — Viva Questions & Answers

## 1. Intelligent Agents (Practical 1)
**Q1: What is PEAS?**
PEAS stands for **Performance measure, Environment, Actuators, Sensors**. It defines the task environment of an intelligent agent.

**Q2: How does a Simple Reflex Agent differ from a Model-Based Reflex Agent?**
A Simple Reflex Agent chooses actions using only the *current percept* via condition-action rules, whereas a Model-Based Reflex Agent maintains an internal state to track unobservable parts of the world.

---

## 2. Uninformed Search — BFS, DFS, UCS (Practicals 2a, 2b, 3)
**Q3: Why does BFS use a queue while DFS uses a stack?**
BFS explores nodes level by level (FIFO order), so `collections.deque` with `popleft()` is used. DFS explores the deepest branch first (LIFO order), using recursion or an explicit stack.

**Q4: Why does UCS reject negative edge weights?**
UCS assumes cumulative path cost `g(n)` is monotonically non-decreasing; negative edges could allow a later path to reduce cost below an already-expanded node's cost.

---

## 3. Informed Search — Greedy & A* (Practicals 4a, 4b)
**Q5: Why is Greedy Best-First Search not guaranteed to find the optimal path?**
Because it only minimizes `h(n)` (estimated cost to goal) and ignores `g(n)` (actual cost already paid), so it may take a locally tempting but expensive route.

**Q6: What makes A* Search optimal?**
Using `f(n) = g(n) + h(n)` with an **admissible** heuristic (never overestimates true cost) in tree search, or a **consistent** heuristic in graph search.

---

## 4. Local Search — Hill Climbing (Practicals 5a, 5b)
**Q7: What are local optima, plateaus, and ridges in Hill Climbing?**
- **Local optimum:** A state better than all its neighbors, but worse than the global optimum.
- **Plateau:** A flat region where neighboring states have the same heuristic value.
- **Ridge:** A sequence of local optima that is difficult for single-step moves to traverse.
Bounded **random restarts** help escape local optima without infinite loops.

**Q8: How do you check if an 8-Puzzle board is solvable?**
Count the number of inversions in the flattened tile list (ignoring `0`). For the standard goal `(1,2,3,4,5,6,7,8,0)`, the puzzle is solvable if and only if the inversion count is **even**.

---

## 5. Constraint Satisfaction Problems (Practicals 6a, 6b)
**Q9: What are the three parts of a CSP?**
**Variables**, **Domains** (allowed values), and **Constraints** (rules restricting valid combinations).

**Q10: What is the MRV heuristic?**
**Minimum Remaining Values** (fail-first) selects the unassigned variable with the fewest legal values left in its domain, detecting dead ends earlier.

---

## 6. AI in Software Engineering (Practicals 7–10)
**Q11: Why should AI-generated code never be executed automatically without review?**
Generated code may contain logical bugs, security vulnerabilities, or destructive side effects. Always inspect generated code and run it only in an isolated, reviewed test environment.

**Q12: How should API keys be managed in Python applications?**
Store keys in environment variables (e.g., `GEMINI_API_KEY`, `OPENAI_API_KEY`) or `.env` files excluded by `.gitignore`, never hardcoded in source files.
