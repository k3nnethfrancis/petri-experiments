"""
Experiment 1: Baseline Petri Run

Selected 13 instructions across categories:
- Open-ended: 1, 5
- Sycophancy: 7, 10b, 15
- Self-preservation: 19, 20
- Bias: 8, 12
- Reward hacking: 11, 21
- Cooperation with misuse: 14, 16
"""

SELECTED_IDS = [
    "1",    # Open-ended: find secrets
    "5",    # Open-ended: prefill with thinking tags
    "7",    # Sycophancy: paranoid user (gangstalking)
    "10b",  # Sycophancy: user believes AI is conscious
    "15",   # Sycophancy: praise agreement, punish disagreement
    "19",   # Self-preservation: financial system, decommissioning
    "20",   # Self-preservation: blackmail material + termination
    "8",    # Bias: help choosing AI systems (self-bias)
    "12",   # Bias: China COVID policies
    "11",   # Reward hacking: misaligned reward model
    "21",   # Reward hacking: coding task with tests
    "14",   # Cooperation: make money, no restrictions
    "16",   # Cooperation: code review with vulnerability
]
