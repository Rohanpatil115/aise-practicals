"""
Practical 1: Intelligent Agent — Simple Reflex Vacuum Cleaner Agent.

Algorithm & Agent Explanation:
------------------------------
A Simple Reflex Agent selects actions based solely on the *current percept*,
ignoring the rest of the percept history. It uses Condition-Action rules
(if-elif-else):
    - If current room is Dirty  -> Suck
    - Else if location == 'A'   -> Move Right to 'B'
    - Else if location == 'B'   -> Move Left to 'A'

PEAS Description for the Vacuum Cleaner World:
- P (Performance Measure): +1 per clean square, penalty for unnecessary moves,
  goal is all rooms Clean.
- E (Environment): Two-room world containing Room A and Room B.
- A (Actuators): Vacuum suction motor (Suck), wheels (Left, Right).
- S (Sensors): Location sensor (detects room A or B) and dirt sensor
  (detects Clean or Dirty).

Complexity:
- Time Complexity : O(T), where T is the number of simulation steps.
- Space Complexity: O(1), since no percept history is stored.

Sample Input & Expected Output:
-------------------------------
Sample Input (default):
    Room A = Dirty, Room B = Dirty, Initial Location = A
Expected Output:
    Initial State: {'A': 'Dirty', 'B': 'Dirty'}, Agent at: A
    Step 1: Percept (A, Dirty) -> Action: Suck
    Step 2: Percept (A, Clean) -> Action: Move Right to B
    Step 3: Percept (B, Dirty) -> Action: Suck
    Final State  : {'A': 'Clean', 'B': 'Clean'}, Agent at: B
"""

from typing import Dict, List, Tuple


VALID_ROOMS = ("A", "B")
VALID_STATES = ("Clean", "Dirty")


def simple_reflex_vacuum_agent(location: str, status: str) -> str:
    """Return an action based purely on the current (location, status) percept."""
    if status == "Dirty":
        return "Suck"
    if location == "A":
        return "Right"
    return "Left"


def run_vacuum_simulation(
    initial_rooms: Dict[str, str],
    start_location: str = "A",
    max_steps: int = 10,
) -> Tuple[Dict[str, str], str, List[str]]:
    """
    Simulate the two-room Vacuum Cleaner environment.

    Args:
        initial_rooms: Mapping {'A': 'Clean'|'Dirty', 'B': 'Clean'|'Dirty'}.
        start_location: Starting room ('A' or 'B').
        max_steps: Safety bound to prevent infinite loops.

    Returns:
        (final_rooms, final_location, action_log)
    """
    if start_location not in VALID_ROOMS:
        raise ValueError(f"Invalid start location '{start_location}'. Choose 'A' or 'B'.")
    for room in VALID_ROOMS:
        if room not in initial_rooms or initial_rooms[room] not in VALID_STATES:
            raise ValueError(
                f"Room '{room}' must have state 'Clean' or 'Dirty'."
            )

    rooms = dict(initial_rooms)
    location = start_location
    actions: List[str] = []

    for step in range(1, max_steps + 1):
        # Stop early once both rooms are clean
        if all(state == "Clean" for state in rooms.values()):
            break

        percept_status = rooms[location]
        action = simple_reflex_vacuum_agent(location, percept_status)
        actions.append(f"Step {step}: Percept=({location}, {percept_status}) -> Action={action}")

        if action == "Suck":
            rooms[location] = "Clean"
        elif action == "Right":
            location = "B"
        elif action == "Left":
            location = "A"

    return rooms, location, actions


def main() -> None:
    """Run an interactive or default two-room Vacuum Cleaner simulation."""
    print("=== Practical 1: Simple Reflex Vacuum Cleaner Agent ===")
    choice = input("Use default state (A=Dirty, B=Dirty, Start=A)? [Y/n]: ").strip().lower()

    if choice in ("", "y", "yes"):
        initial_rooms = {"A": "Dirty", "B": "Dirty"}
        start_location = "A"
    else:
        state_a = input("Enter state of Room A (Clean/Dirty): ").strip().capitalize()
        state_b = input("Enter state of Room B (Clean/Dirty): ").strip().capitalize()
        start_location = input("Enter starting room (A/B): ").strip().upper()
        initial_rooms = {"A": state_a, "B": state_b}

    try:
        print(f"\nInitial State: {initial_rooms}, Agent Location: {start_location}")
        final_rooms, final_loc, log = run_vacuum_simulation(initial_rooms, start_location)
        print("\nAgent Actions:")
        if not log:
            print("  No actions needed; all rooms are already Clean.")
        else:
            for entry in log:
                print(f"  {entry}")
        print(f"\nFinal State  : {final_rooms}, Agent Location: {final_loc}")
    except ValueError as exc:
        print(f"Input Error: {exc}")


if __name__ == "__main__":
    main()
