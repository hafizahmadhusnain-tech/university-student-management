from typing import List, Optional


# 1. Off-by-one error & empty list crash
def average_score(scores: List[int]) -> float:
    total = 0
    for i in range(len(scores) - 1):  # Bug: skips the last element
        total += scores[i]
    return total / len(scores)
